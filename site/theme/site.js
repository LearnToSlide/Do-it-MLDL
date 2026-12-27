// 휴대폰에서는 목차를 접은 채로 시작한다.
const contents = document.querySelector('.side details')
if (contents && matchMedia('(max-width: 860px)').matches) contents.open = false

// 목차가 길어도 지금 보는 장이 바로 보이게 한다.
const current = contents?.querySelector('[aria-current]')
if (current && contents.scrollHeight > contents.clientHeight) {
  contents.scrollTop = current.offsetTop - contents.clientHeight / 2
}

// 지금 읽는 소제목을 오른쪽 목차에 표시한다.
const outline = document.querySelector('.outline')
if (outline) {
  const links = [...outline.querySelectorAll('a')]
  const headings = links.map(link => document.getElementById(link.hash.slice(1)))
  let shown
  const update = () => {
    const atEnd = innerHeight + scrollY >= document.documentElement.scrollHeight - 4
    const passed = headings.filter(heading => heading.getBoundingClientRect().top < 120).length
    const link = links[atEnd ? links.length - 1 : Math.max(0, passed - 1)]
    if (link === shown) return
    shown?.removeAttribute('aria-current')
    link.setAttribute('aria-current', 'true')
    shown = link
    if (outline.scrollHeight > outline.clientHeight) outline.scrollTop = link.offsetTop - outline.clientHeight / 2
  }
  addEventListener('scroll', update, { passive: true })
  addEventListener('resize', update)
  update()
}

// 애니메이션이 알려 준 높이에 맞춰 칸 크기를 조절한다.
addEventListener('message', event => {
  const height = Number(event.data?.animationHeight)
  if (!(height > 0 && height < 3000)) return
  for (const frame of document.querySelectorAll('.animation iframe')) {
    if (frame.contentWindow === event.source) frame.style.height = `${Math.ceil(height) + 2}px`
  }
})
