"""content/의 글, PPT, 애니메이션을 읽어 _site/에 책 한 권의 사이트를 만든다.

새로 올라온 PPT는 슬라이드마다 그림과 설명 칸을 만들어 장 파일에 적어 둔다.
그래서 Pages CMS에서 그 장을 다시 열면 슬라이드별로 설명을 쓸 수 있다.
"""
import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata
from html import escape
from pathlib import Path
from urllib.parse import quote, unquote

import yaml
from markdown_it import MarkdownIt
from pptx import Presentation
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import get_lexer_by_name
from pygments.util import ClassNotFound

HERE = Path(__file__).resolve().parent  # site 폴더
ROOT = HERE.parent  # 저장소 맨 위
OUT = ROOT / '_site'


def color_code(code, language, _attrs=None):
    """코드에 색을 입힌다. 모르는 언어면 색 없이 보여 준다."""
    try:
        lexer = get_lexer_by_name(language or 'text')
    except ClassNotFound:
        lexer = get_lexer_by_name('text')
    return f'<pre>{highlight(code, lexer, HtmlFormatter(nowrap=True, noclasses=True))}</pre>'


MARKDOWN = MarkdownIt('commonmark', {'highlight': color_code}).enable(['table', 'strikethrough'])


def warn(message):
    # GitHub Actions 실행 화면에 노란 경고로 표시된다.
    print(f'::warning::{message}')


def find_upload(url):
    """'/files/ppt/a.pptx' 같은 주소를 저장소 안의 실제 파일로 바꾼다."""
    path = (ROOT / str(url or '').lstrip('/')).resolve()
    if '%' in path.name and not path.exists():
        path = path.with_name(unquote(path.name))
    if not path.is_relative_to(ROOT / 'files'):
        return None
    if path.is_file():
        return path
    # 한글 파일명은 컴퓨터마다 글자 조합 방식이 달라서 통일한 뒤 비교한다.
    if path.parent.is_dir():
        wanted = unicodedata.normalize('NFC', path.name)
        for other in path.parent.iterdir():
            if unicodedata.normalize('NFC', other.name) == wanted:
                return other
    return None


def notice(message):
    return f'<p class="notice">{escape(message)}</p>'


# ── 내용 조각 ────────────────────────────────────────────

def render_text(section, base):
    html = MARKDOWN.render(str(section.get('body') or ''))
    html = re.sub(r'(src|href)="/files/', rf'\1="{base}files/', html)
    return f'<div class="prose">{html}</div>'


def render_code(section):
    title = f'<h3>{escape(section["title"])}</h3>' if section.get('title') else ''
    code = str(section.get('code') or '').strip('\n')
    return f'<div class="prose">{title}{color_code(code, section.get("language"))}</div>'


def file_size(path):
    size = path.stat().st_size
    return f'{size / 1024 / 1024:.1f}MB' if size >= 1024 * 1024 else f'{max(1, round(size / 1024))}KB'


def download_link(source, base, text):
    href = base + quote(source.relative_to(ROOT).as_posix())
    name = unicodedata.normalize('NFC', source.name)
    return f'<a href="{href}" download="{escape(name, quote=True)}">{text}</a> ({escape(name)}, {file_size(source)})'


def render_notebook(section, base):
    source = find_upload(section.get('file'))
    if not source:
        warn(f"실습 파일을 찾지 못했습니다: {section.get('file')}")
        return notice('실습 파일을 찾지 못했습니다.')
    title = escape(section.get('title') or '실습 파일')
    links = f'<p>{download_link(source, base, "실습 파일 내려받기")}</p>'
    repository = os.environ.get('GITHUB_REPOSITORY')
    if repository:
        path = quote(f"{repository}/blob/{os.environ.get('GITHUB_REF_NAME', 'main')}/{source.relative_to(ROOT).as_posix()}")
        links += f'<p><a href="https://colab.research.google.com/github/{path}" target="_blank" rel="noopener">Colab에서 열기</a></p>'
    return f'<section class="notebook"><h3>{title}</h3>{links}</section>'


DATA_CODE = {
    '.csv': 'import pandas as pd\n\ndf = pd.read_csv("{url}")\ndf.head()',
    '.tsv': 'import pandas as pd\n\ndf = pd.read_csv("{url}", sep="\\t")\ndf.head()',
    '.xlsx': 'import pandas as pd\n\ndf = pd.read_excel("{url}")\ndf.head()',
    '.parquet': 'import pandas as pd\n\ndf = pd.read_parquet("{url}")\ndf.head()',
}
DATA_CODE_OTHER = '!wget -q "{url}" -O "{name}"'


def render_data(section, base):
    """어떤 확장자든 내려받기 링크와 Colab에서 불러오는 코드를 보여 준다."""
    title = escape(section.get('title') or '데이터 파일')
    parts = []
    source = find_upload(section.get('file'))
    link = str(section.get('link') or '').strip()
    if source:
        parts.append(f'<p>{download_link(source, base, "데이터 내려받기")}</p>')
    elif section.get('file'):
        warn(f"데이터 파일을 찾지 못했습니다: {section.get('file')}")
        parts.append(notice('데이터 파일을 찾지 못했습니다.'))
    if re.match(r'https?://', link):
        parts.append(f'<p><a href="{escape(link, quote=True)}" target="_blank" rel="noopener">데이터 받는 곳 열기</a></p>')
    if section.get('note'):
        parts.append(f'<p>{escape(str(section["note"]).strip())}</p>')
    repository = os.environ.get('GITHUB_REPOSITORY')
    if source and repository:
        path = quote(f"{repository}/{os.environ.get('GITHUB_REF_NAME', 'main')}/{source.relative_to(ROOT).as_posix()}")
        template = DATA_CODE.get(source.suffix.lower())
        code = (template or DATA_CODE_OTHER).format(
            url=f'https://raw.githubusercontent.com/{path}', name=unicodedata.normalize('NFC', source.name))
        parts.append(f'<p>Colab에서 불러오는 코드</p>{color_code(code, "python" if template else "text")}')
    return f'<section class="prose"><h3>{title}</h3>{"".join(parts) or notice("데이터 파일이나 주소를 넣어 주세요.")}</section>'


def render_ppt(section, base):
    source = find_upload(section.get('file'))
    download = f'<p>{download_link(source, base, "PPT 내려받기")}</p>' if source else ''
    slides = section.get('slides') or []
    if not slides:
        return download + notice('PPT를 변환하지 못했습니다. PowerPoint에서 pptx 파일로 다시 저장해 올려 주세요.')
    parts = []
    for number, slide in enumerate(slides, 1):
        image = find_upload(slide.get('image'))
        picture = ''
        if image:
            alt = escape(str(slide.get('title') or f'슬라이드 {number}'), quote=True)
            src = base + quote(image.relative_to(ROOT).as_posix())
            picture = f'<img src="{src}" alt="{alt}" loading="lazy">'
        text = render_text({'body': slide.get('text')}, base) if slide.get('text') else ''
        heading = escape(' '.join(str(slide.get('title') or '').split()), quote=True)
        parts.append(f'<figure class="slide" data-heading="{heading}">{picture}<figcaption>{text}</figcaption></figure>')
    return download + ''.join(parts)


def render_animation(section, base):
    source = find_upload(section.get('file'))
    if not source:
        warn(f"애니메이션 파일을 찾지 못했습니다: {section.get('file')}")
        return notice('애니메이션 파일을 찾지 못했습니다.')
    title = escape(section.get('title') or '애니메이션', quote=True)
    src = base + quote(source.relative_to(ROOT).as_posix())
    return (f'<figure class="animation"><h3>{title}</h3>'
            f'<iframe src="{src}" title="{title}" sandbox="allow-scripts" loading="lazy"></iframe></figure>')


def render_section(section, base):
    kind = section.get('_block')
    if kind == 'text':
        return render_text(section, base)
    if kind == 'ppt':
        return render_ppt(section, base)
    if kind == 'code':
        return render_code(section)
    if kind == 'notebook':
        return render_notebook(section, base)
    if kind == 'data':
        return render_data(section, base)
    if kind == 'animation':
        return render_animation(section, base)
    return ''


def render_sections(chapter, base):
    parts = [render_section(section, base) for section in chapter['sections']]
    return ''.join(f'<div class="item">{part}</div>' for part in parts if part) or notice('아직 내용이 없습니다.')


# ── PPT를 슬라이드별 그림과 설명 칸으로 바꾸기 ───────────────

CREATION_ID = '{http://schemas.microsoft.com/office/powerpoint/2010/main}creationId'


def note_markdown(slide):
    """슬라이드 노트를 글 편집기에서 그대로 보이는 마크다운으로 바꾼다."""
    if not slide.has_notes_slide or not slide.notes_slide.notes_text_frame:
        return ''
    lines = [line.strip() for line in re.split(r'[\n\v]', slide.notes_slide.notes_text_frame.text)]
    escaped = [re.sub(r'([\\`*_\[\]<>#~|])', r'\\\1', line) for line in lines if line]
    # 줄 첫머리의 "1." 이나 "-"가 목록으로 바뀌지 않게 한다.
    return '\n\n'.join(re.sub(r'^(\d+)([.)])|^([-+])', lambda m: f'{m[1]}\\{m[2]}' if m[1] else f'\\{m[3]}', line)
                       for line in escaped)


def slide_info(slide):
    shape = slide.shapes.title
    title = ' '.join(shape.text_frame.text.split()) if shape is not None else ''
    # PowerPoint가 슬라이드마다 붙이는 고유 번호. 순서를 바꿔도 같은 슬라이드를 알아볼 수 있다.
    mark = next(slide._element.iter(CREATION_ID), None)
    key = f"c{mark.get('val')}" if mark is not None else f'{slide.slide_id}-{title}'
    return {'title': title, 'key': key, 'note': note_markdown(slide)}


def convert_ppt(source, folder):
    # 숨긴 슬라이드는 PDF에 나오지 않으므로 설명 칸도 만들지 않는다.
    slides = [slide_info(s) for s in Presentation(source).slides if s._element.get('show') not in ('0', 'false')]
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copy(source, Path(tmp) / 'deck.pptx')
        subprocess.run(
            ['soffice', f'-env:UserInstallation=file://{tmp}/profile', '--headless',
             '--convert-to', 'pdf', '--outdir', tmp, str(Path(tmp) / 'deck.pptx')],
            check=True, timeout=300, stdout=subprocess.DEVNULL)
        subprocess.run(
            ['pdftoppm', '-jpeg', '-jpegopt', 'quality=85', '-scale-to-x', '1600', '-scale-to-y', '-1',
             str(Path(tmp) / 'deck.pdf'), str(Path(tmp) / 'slide')],
            check=True, timeout=300)
        images = sorted(Path(tmp).glob('slide-*.jpg'))
        if len(images) != len(slides):
            raise RuntimeError(f'슬라이드 {len(slides)}장 중 {len(images)}장만 그림이 됐습니다')
        shutil.rmtree(folder, ignore_errors=True)
        folder.mkdir(parents=True)
        for info, image in zip(slides, images):
            shutil.copy(image, folder / image.name)
            info['image'] = '/' + (folder / image.name).relative_to(ROOT).as_posix()
    return slides


def file_digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()[:16]


def has_new_ppt():
    """변환할 PPT가 있는지 본다. 없으면 GitHub가 변환 도구 설치를 건너뛴다."""
    for path in (ROOT / 'content' / 'chapters').glob('*.md'):
        for section in read_chapter(path)[0].get('sections') or []:
            source = find_upload(section.get('file')) if section.get('_block') == 'ppt' else None
            if source and section.get('converted') != file_digest(source):
                return True
    return False


def update_ppt_section(section):
    """PPT가 새로 올라왔거나 바뀌었으면 설명 칸을 다시 만든다. 바뀐 것이 있으면 True."""
    source = find_upload(section.get('file'))
    if not source:
        if section.get('file'):
            warn(f"PPT 파일을 찾지 못했습니다: {section['file']}")
        return False
    digest = file_digest(source)
    if section.get('converted') == digest:
        return False
    try:
        slides = convert_ppt(source, ROOT / 'files' / 'slides' / digest)
    except Exception as error:
        warn(f'{source.name} 변환 실패: {error}')
        return False

    old = {slide.get('key'): slide for slide in section.get('slides') or [] if slide.get('key')}
    for slide in slides:
        before = old.pop(slide['key'], None)
        written = (before or {}).get('text') or ''
        # 저자가 쓴 설명은 그대로 두고, 손대지 않은 칸만 새 노트로 채운다.
        untouched = not written or written.strip() == (before.get('note') or '').strip()
        slide['text'] = slide['note'] if untouched else written
    for slide in old.values():
        if slide.get('text'):
            warn(f"{source.name}에서 없어진 슬라이드의 설명을 뺐습니다: {slide.get('title') or slide['key']}")
    section['slides'] = [{k: s[k] for k in ('image', 'title', 'text', 'note', 'key')} for s in slides]
    section['converted'] = digest
    return True


class Dumper(yaml.SafeDumper):
    pass


Dumper.add_representer(str, lambda d, v: d.represent_scalar('tag:yaml.org,2002:str', v, style='|' if '\n' in v else None))


def update_chapters():
    used = set()
    for path in (ROOT / 'content' / 'chapters').glob('*.md'):
        data, rest = read_chapter(path)
        sections = [s for s in data.get('sections') or [] if s.get('_block') == 'ppt']
        if any([update_ppt_section(s) for s in sections]):
            front = yaml.dump(data, Dumper=Dumper, allow_unicode=True, sort_keys=False, width=10**6)
            path.write_text(f'---\n{front}---{rest}', encoding='utf-8')
        used.update(s['converted'] for s in sections if s.get('converted'))
    # 어느 장에서도 쓰지 않는 예전 슬라이드 그림은 지운다.
    for folder in (ROOT / 'files' / 'slides').glob('*'):
        if folder.is_dir() and folder.name not in used:
            shutil.rmtree(folder)


def save_to_repository():
    """GitHub에서 실행 중이면 새로 만든 설명 칸과 그림을 저장소에 저장한다."""
    if os.environ.get('GITHUB_ACTIONS') != 'true':
        return
    git = lambda *args: subprocess.run(['git', *args], cwd=ROOT, check=True)
    git('add', '-A', 'content/chapters', 'files')
    if subprocess.run(['git', 'diff', '--cached', '--quiet'], cwd=ROOT).returncode == 0:
        return
    git('config', 'user.name', 'github-actions[bot]')
    git('config', 'user.email', '41898282+github-actions[bot]@users.noreply.github.com')
    git('commit', '-qm', 'PPT 슬라이드별 설명 칸 만들기')
    git('push')


# ── 책과 페이지 ──────────────────────────────────────────

def read_chapter(path):
    """장 파일을 입력 칸의 값과 그 뒤의 나머지 글로 나눈다."""
    content = path.read_text(encoding='utf-8')
    match = re.match(r'---\n(.*?)\n---', content, re.S)
    if not match:
        return {}, content
    return yaml.safe_load(match[1]) or {}, content[match.end():]


def load_chapters():
    chapters = []
    for path in (ROOT / 'content' / 'chapters').glob('*.md'):
        data, _ = read_chapter(path)
        if data.get('draft'):
            continue
        order = data.get('order')
        chapters.append({
            'slug': path.stem, 'title': str(data.get('title') or path.stem),
            'order': order if isinstance(order, (int, float)) else 9999,
            'authors': str(data.get('authors') or '').strip(),
            'sections': data.get('sections') or [],
        })
    return sorted(chapters, key=lambda c: (c['order'], c['slug']))


def load_parts(book):
    """book.yml의 부 목록을 시작 장 순서대로 읽는다. 제목에 "제1부"가 없으면 붙인다."""
    parts = [p for p in book.get('parts') or [] if isinstance(p, dict) and isinstance(p.get('start'), (int, float))]
    parts.sort(key=lambda p: p['start'])
    result = []
    for number, part in enumerate(parts, 1):
        title = str(part.get('title') or '').strip()
        if not re.match(r'(제\s*)?\d+\s*부', title):
            title = f'제{number}부: {title}' if title else f'제{number}부'
        result.append({'title': title, 'start': part['start']})
    return result


def number_label(chapter):
    return '' if chapter['order'] == 9999 else f"{chapter['order']:g}장"


def chapter_authors(chapter):
    return f'<p class="authors">작성: {escape(chapter["authors"])}</p>' if chapter['authors'] else ''


def chapter_name(chapter):
    label = number_label(chapter)
    return f'{label}. {chapter["title"]}' if label else chapter['title']


def chapter_links(chapters, parts, base, current=None):
    """장 목록을 부 제목 아래에 묶는다. 첫 부보다 앞선 장과 순서가 없는 장은 묶지 않는다."""
    items, shown = [], None
    for chapter in chapters:
        part = next((p for p in reversed(parts) if p['start'] <= chapter['order'] < 9999), None)
        if part and part is not shown:
            items.append(f'<li class="part">{escape(part["title"])}</li>')
            shown = part
        mark = ' aria-current="page"' if chapter is current else ''
        items.append(f'<li><a href="{base}{quote(chapter["slug"])}/"{mark}>{escape(chapter_name(chapter))}</a></li>')
    return f'<ol class="toc">{"".join(items)}</ol>'


def add_headings(html):
    """본문의 소제목과 슬라이드 제목에 주소를 붙이고, 소제목 목차에 쓸 목록을 만든다."""
    found = []

    def mark(match):
        if match['slide'] is not None:
            text, level = match['slide'], 3
            if not text or (found and found[-1][2] == text):
                return match[0]
            opening = '<figure class="slide"'
        else:
            text = re.sub(r'<[^>]+>', '', match['text']).strip()
            level = 3 if match['level'] == '3' else 2
            if not text:
                return match[0]
            opening = f'<h{level}'
        key = f'h{len(found) + 1}'
        found.append((level, key, text))
        if match['slide'] is not None:
            return f'{opening} id="{key}">'
        return f'{opening} id="{key}">{match["text"]}</h{level}>'

    html = re.sub(r'<h(?P<level>[123])>(?P<text>.*?)</h(?P=level)>|<figure class="slide" data-heading="(?P<slide>[^"]*)">',
                  mark, html, flags=re.S)
    return html, found


def heading_links(headings):
    top = min((level for level, _, _ in headings), default=2)
    return '<ol>' + ''.join(f'<li class="depth{level - top}"><a href="#{key}">{text}</a></li>'
                            for level, key, text in headings) + '</ol>'


def write_page(folder, title, base, body):
    template = (HERE / 'theme' / 'page.html').read_text(encoding='utf-8')
    values = {'title': escape(title), 'base': base, 'body': body}
    html = re.sub(r'\{\{(\w+)\}\}', lambda m: values[m[1]], template)
    target = OUT / folder
    target.mkdir(parents=True, exist_ok=True)
    (target / 'index.html').write_text(html, encoding='utf-8')


def main():
    update_chapters()
    save_to_repository()

    shutil.rmtree(OUT, ignore_errors=True)
    OUT.mkdir()
    for name in ('images', 'animations', 'slides', 'ppt', 'notebooks', 'data'):
        if (ROOT / 'files' / name).is_dir():
            shutil.copytree(ROOT / 'files' / name, OUT / 'files' / name)
    shutil.copy(HERE / 'theme' / 'style.css', OUT)
    shutil.copy(HERE / 'theme' / 'site.js', OUT)
    shutil.copytree(HERE / 'theme' / 'fonts', OUT / 'fonts')

    book = yaml.safe_load((ROOT / 'content' / 'book.yml').read_text(encoding='utf-8')) or {}
    title = str(book.get('title') or '제목 없는 책')
    chapters, parts = load_chapters(), load_parts(book)
    authors = f'<p class="authors">{escape(str(book["authors"]))}</p>' if book.get('authors') else ''
    write_page('', title, '',
               f'<main class="cover"><h1>{escape(title)}</h1><p>{escape(str(book.get("description") or ""))}</p>{authors}'
               f'{chapter_links(chapters, parts, "") if chapters else notice("아직 올린 장이 없습니다.")}</main>')

    base = '../'
    for i, chapter in enumerate(chapters):
        before = chapters[i - 1] if i > 0 else None
        after = chapters[i + 1] if i + 1 < len(chapters) else None
        link = lambda c, kind, text: f'<a class="{kind}" href="../{quote(c["slug"])}/">{text}</a>' if c else ''
        content, headings = add_headings(render_sections(chapter, base))
        # 소제목이 하나뿐이면 목차를 띄우지 않는다.
        outline = heading_links(headings) if len(headings) > 1 else ''
        body = (
            f'<aside class="side"><a class="book" href="{base}./">{escape(title)}</a>'
            f'<details open><summary>목차</summary><nav aria-label="목차">{chapter_links(chapters, parts, base, chapter)}</nav></details></aside>'
            f'<div class="reader"><header class="bar">{link(before, "prev", "이전 장")}{link(after, "next", "다음 장")}</header>'
            f'<div class="columns"><main><h1>{escape(chapter_name(chapter))}</h1>{chapter_authors(chapter)}'
            + (f'<details class="outline-small"><summary>이 장의 내용</summary>{outline}</details>' if outline else '') +
            f'{content}<nav class="pager" aria-label="이전 장과 다음 장">'
            f'{link(before, "prev", "이전: " + escape(before["title"]) if before else "")}'
            f'{link(after, "next", "다음: " + escape(after["title"]) if after else "")}</nav></main>'
            + (f'<nav class="outline" aria-label="이 장의 내용"><p>이 장의 내용</p>{outline}</nav>' if outline else '') +
            '</div></div>')
        write_page(chapter['slug'], f'{chapter["title"]} | {title}', base, body)
    print('완성: _site')


if __name__ == '__main__':
    if '--has-new-ppt' in sys.argv:
        print(str(has_new_ppt()).lower())
    else:
        main()
