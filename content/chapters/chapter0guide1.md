---
title: 올리는 방법
order: 0.1
authors: 이창권
draft: false
sections:
  - body: 이 장은 사이트가 어떻게 보이는지 확인하는 **예시**입니다.
    _block: text
  - file: /files/animations/guide-1-upload.html
    title: PPT 올리기
    _block: animation
  - body: |-
      \[ 1단계. PPT 올리기 \]

      1\. Pages CMS에서 레포지토리(예: Do-it-MLDL)를 열어요.

      2\. 왼쪽 메뉴에서 장을 누르고, 오른쪽 위 새 장 추가를 눌러요.

      3\. 장 제목과 순서(예: 3)를 적어요.

      4\. 그 아래 내용 칸에서 Add item을 눌러요.

      5\. PPT, 글, 애니메이션 버튼이 나오면 PPT를 눌러요.

      6\. PPT 파일 칸의 Upload를 눌러 컴퓨터에 있는 pptx 파일을 골라요.

      7\. 저장(Save)해요. 이때 슬라이드별 설명 칸은 비어 있는 것이 정상이에요. 여기서 Add item을 누르지 마세요.
    _block: text
  - file: /files/animations/guide-2-wait.html
    title: 깃허브 기다리기
    _block: animation
  - body: >-
      \[ 2단계. 기다리기 \]


      1\. 저장하면 GitHub가 PPT를 슬라이드 그림으로 바꿔요. Actions 맨 위 항목이 노란색에서 초록색 체크가 되면 끝난
      거예요.
    _block: text
  - file: /files/animations/guide-3-write.html
    title: 슬라이드마다 설명 쓰기
    _block: animation
  - body: |-
      \[ 3단계. 슬라이드마다 설명 쓰기 \]

      1\. Pages CMS에서 왼쪽 장을 다시 누르고, 새로고침(F5)해요.

      2\. 방금 만든 장의 Edit를 눌러요.

      3\. 슬라이드별 설명을 쓰고 저장하면 몇 분 뒤 사이트에 슬라이드, 설명, 슬라이드, 설명 순서로 나와요.
    _block: text
  - file: /files/notebooks/노트북_01장.ipynb
    title: ipynb 파일 예시
    _block: notebook
  - body: 이렇게 ipynb 파일을 업로드할 수도 있다
    _block: text
  - title: code 예시
    language: python
    code: >
      !pip install koreanize_matplotlib  # 그래프용 한글 폰트 설치

      import koreanize_matplotlib

      import pandas as pd; import numpy as np; import seaborn as sns; import
      matplotlib.pyplot as plt
    _block: code
  - body: 이렇게 코드를 작성할 수도 있습니다.
    _block: text
---
