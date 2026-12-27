---
title: 콘텐츠별 사용 방법
order: 0.2
authors: 이창권
draft: false
sections:
  - body: >-
      장의 **내용** 칸에서 **Add item**을 누르면 "Choose a content block"이라는 글과 함께 버튼 여섯 개가
      나와요. 넣고 싶은 것을 하나 고르면 돼요.


      | 버튼 | 언제 쓰나요 | 준비할 것 |

      | --- | --- | --- |

      | PPT | 슬라이드를 한 장씩 설명할 때 | pptx 파일 |

      | 글 | 설명, 제목, 표, 그림을 넣을 때 | 없음 |

      | 코드 | 짧은 코드를 보여 줄 때 | 복사한 코드 |

      | 실습 파일 (ipynb) | 읽는 사람이 직접 실행해 보게 할 때 | ipynb 파일 |

      | 데이터 파일 | 실습에 쓸 데이터를 나눠 줄 때 | csv, xlsx, json, zip 등 |

      | 애니메이션 | 움직임으로 개념을 보여 줄 때 | html 파일 |


      Item은 위에서 아래로 놓인 순서 그대로 사이트에 나와요. 중간에 끼워 넣으려면 Item의 ⋯ 메뉴에서 **Insert
      above**(위에 넣기)나 **Insert below**(아래에 넣기)를 눌러요.
    _block: text
  - body: |-
      ## PPT

      PPT 파일 하나가 Item 하나예요. 슬라이드가 20장이어도 Item은 하나만 만들어요.
    _block: text
  - file: /files/animations/how-1-ppt.html
    title: PPT 사용 방법
    _block: animation
  - body: >-
      1. **PPT**를 고르고 **Upload**로 pptx 파일을 올린 뒤 **Save**를 눌러요.

      2. 몇 분 기다려요. 그동안 슬라이드가 그림으로 바뀌어요.

      3. 새로고침(F5)하고 장을 다시 열어요. 같은 Item 안에 **슬라이드 그림과 설명 칸**이 슬라이드 수만큼 생겨 있어요.

      4. 슬라이드마다 설명을 쓰고 **Save**를 눌러요.


      - 올린 직후에 설명 칸이 비어 있는 것은 정상이에요. 칸을 직접 추가하지 마세요.

      - PPT의 슬라이드 노트에 적어 둔 글은 설명 칸에 미리 들어가 있어요.

      - 설명을 비워 두면 슬라이드 그림만 나와요.

      - PPT를 고쳤다면 새 Item을 만들지 말고, **같은 Item의 PPT 파일만 새 파일로 바꿔요**. 써 둔 설명은 그대로
      남고, 새로 넣은 슬라이드만 새 설명 칸이 생겨요. 지운 슬라이드의 설명은 함께 없어져요.

      - PPT 안의 움직임 효과는 나오지 않아요. 움직임이 필요하면 아래의 애니메이션을 써요.

      - 사이트에는 PPT 내려받기 링크도 함께 나와요.
    _block: text
  - body: |-
      ## 글

      PPT 없이 설명만 쓰거나, 다른 Item 사이에 설명을 넣을 때 써요.
    _block: text
  - file: /files/animations/how-2-text.html
    title: 글 사용 방법
    _block: animation
  - body: |-
      1. **글**을 고르고 상자 안에 바로 써요.
      2. 제목으로 만들 글자를 끌어서 선택해요. 작은 메뉴가 나오면 **Heading 2**를 골라요. **B**는 굵은 글씨예요.
      3. 그림 파일은 상자 안으로 끌어다 놓아요.
      4. **Save**를 눌러요.

      빈 줄에서 `/`를 누르면 목록, 표 같은 것을 고르는 메뉴가 나와요.
    _block: text
  - body: |-
      ## 코드

      코드를 색이 있는 상자로 보여 줘요. 사이트에서 코드가 실행되지는 않아요.
    _block: text
  - file: /files/animations/how-3-code.html
    title: 코드 사용 방법
    _block: animation
  - body: |-
      1. **코드**를 고르고 **언어**를 확인해요. 처음에는 Python이에요.
      2. 코드를 복사해서 붙여넣어요. 들여쓰기도 그대로 들어가요.
      3. **Save**를 눌러요. 코드 제목은 비워 둬도 돼요.

      출력 결과도 보여 주려면 코드 Item을 하나 더 만들고, 언어를 **실행 결과 (색 없음)** 으로 골라요.
    _block: text
  - body: |-
      ## 실습 파일 (ipynb)

      읽는 사람이 코드를 직접 실행해 보게 할 때 써요.
    _block: text
  - file: /files/animations/how-4-notebook.html
    title: 실습 파일 사용 방법
    _block: animation
  - body: |-
      1. Colab에서 만들었다면 **파일 → 다운로드 → .ipynb 다운로드**로 파일을 받아요.
      2. **실습 파일 (ipynb)** 을 고르고 **Upload**로 올려요.
      3. 실습 제목을 적고 **Save**를 눌러요.

      - 사이트에는 **실습 파일 내려받기**와 **Colab에서 열기** 링크가 나와요. 노트북 내용이 사이트에 펼쳐지지는 않아요.
      - Colab에서 실행하려면 구글 계정이 필요해요.
      - 누구나 받을 수 있는 파일이니, 올리기 전에 비밀번호, API 키, 학생 정보가 없는지 확인해요.
    _block: text
  - body: |-
      ## 데이터 파일

      csv, xlsx, json, zip, txt처럼 확장자가 달라도 모두 이 버튼으로 올려요.
    _block: text
  - file: /files/animations/how-5-data.html
    title: 데이터 파일 사용 방법
    _block: animation
  - body: >-
      1. **데이터 파일**을 고르고 데이터 이름을 적어요.

      2. **Upload**로 파일을 올려요.

      3. 설명과 출처를 적고 **Save**를 눌러요.


      - 사이트에는 **데이터 내려받기** 링크와 **Colab에서 불러오는 코드**가 나와요. 코드를 복사해서 Colab에 붙여넣으면
      파일을 따로 올리지 않아도 돼요.

      - 파일 하나는 20MB까지예요. 더 크면 구글 드라이브에 "링크가 있는 모든 사용자"로 공유하고, **데이터 주소** 칸에 그
      주소를 붙여넣어요.

      - 파일이 여러 개면 zip 하나로 묶어서 올려요.

      - csv를 불러올 때 글자 오류가 나면 코드의 주소 뒤에 `, encoding="cp949"`를 붙여 봐요. 엑셀에서 저장한 한글
      csv에서 자주 생겨요.

      - 누구나 받을 수 있어요. 이름, 학번 같은 개인정보가 없는지, 다른 곳에서 받은 데이터라면 나눠 줘도 되는지 확인해요.
    _block: text
  - body: |-
      ## 애니메이션

      애니메이션은 **html 파일**로 만들어야 해요. mp4, gif, PPT 파일은 여기에 올릴 수 없어요.
    _block: text
  - file: /files/animations/how-6-animation.html
    title: 애니메이션 사용 방법
    _block: animation
  - body: >-
      **먼저 html 파일을 만들어요**


      1. [애니메이션
      틀](https://github.com/LearnToSlide/Do-it-MLDL/blob/main/site/animation-template.html)을
      열고, 오른쪽 위의 내려받기 버튼(Download raw file)을 눌러요.

      2. Claude나 ChatGPT 같은 AI에 그 파일을 올리고, 아래 요청 글의 빈칸을 채워서 함께 보내요.

      3. 받은 html 파일을 더블클릭해서 열어요. 끝까지 재생하면서 **내용이 맞는지** 확인해요. 틀린 곳은 AI에 몇 초쯤의 무엇이
      틀렸는지 알려 주고 고쳐요.
    _block: text
  - title: AI에 보낼 요청 글
    language: text
    code: |-
      첨부한 애니메이션 틀(html)의 규칙을 지켜서 개념 애니메이션을 만들어 줘.

      개념:
      보고 나서 기억할 한 문장:
      화면에 나올 물건:
      진행 순서:
       1)
       2)
       3)
      꼭 맞아야 하는 숫자나 사실:
      길이: 20초쯤

      "장면 시작"과 "장면 끝" 사이만 새로 쓰고, 완성된 html 파일 전체를 줘.
    _block: code
  - body: |-
      **그다음 사이트에 올려요**

      1. **애니메이션**을 고르고 **Upload**로 html 파일을 올려요.
      2. 애니메이션 제목을 적고 **Save**를 눌러요. 제목은 꼭 적어야 해요.
      3. 몇 분 뒤 사이트에 재생 버튼이 있는 애니메이션이 나와요.
    _block: text
---
