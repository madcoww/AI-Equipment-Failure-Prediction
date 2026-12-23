# AI Equipment Failure Prediction

「설비 고장을 예측하는 AI 데이터 분석」 수업의 실습 코드, 과제, 데이터, 강의자료와 노션 정리본을 함께 모은 학습 저장소입니다.

## 일정 진행률

**88.6% · 전체 114일 중 101일 경과** — 2026년 12월 23일 기준

`█████████████████░░░` 88.6%

과정 기간 2026년 9월 14일 ~ 2027년 1월 5일의 달력 날짜 기준이며, 개인 복습 완료율은 아닙니다. 수업·프로젝트 일정(55일차)은 12월 15일에 마쳤습니다.

## 폴더 구성

| 경로 | 내용 |
| --- | --- |
| [practice/](practice/) | 일차별 실습 코드와 Jupyter Notebook, 실습 관련 파일 |
| [homework/](homework/) | 과제 풀이 Notebook과 PDF |
| [data/](data/) | CSV·Excel 데이터, 통계 학습 예제와 참고자료 |
| [lectures/](lectures/) | 수업에 사용하는 강의 PDF·교안 |
| [web/](web/) | HTML·CSS·JavaScript 웹 기초 실습 |
| [tenserflow/](tenserflow/) | TensorFlow 딥러닝 기초 노트와 타이타닉 실습 |

## 학습 내용

- Python 기초
- NumPy·Pandas를 활용한 데이터 처리와 분석
- MySQL·SQL 기초
- Git·GitHub를 활용한 학습 기록 관리
- Matplotlib·Seaborn을 활용한 시각화와 통계·확률 기초
- HTML·CSS·JavaScript 웹 기초
- 시계열 데이터 분석: 시간 인덱스·집계, 추세·변동성, 리샘플링과 결측·누락 시점 전처리 (NASA C-MAPSS 데이터)
- TensorFlow 딥러닝 기초 (타이타닉 실습)
- 철강 공정과 설비 신호, 센서 고장 판별, P-F 간격, 예지보전 대상 선정과 라벨 설계
- 머신러닝 기초와 Z-score 이상탐지, API·JSON 실습

## 실습 파일 사용 방법

VS Code 또는 Jupyter에서 `practice/`의 실습 파일을 열어 실행합니다. Notebook(`.ipynb`)은 맨 위 코드 칸부터 차례로 실행합니다.

실습에 필요한 라이브러리를 설치하고, 데이터 경로는 자신의 파일 위치에 맞게 수정해 주세요.

11월 16일 실습은 [머신러닝·Z-score](practice/day34/day34_note.ipynb)와 [API·JSON](practice/day34/api_note.ipynb)에 있습니다. 머신러닝 실습은 [MIMII](data/25_mimii_features.csv)와 [C-MAPSS](data/25_cmapss_sample.csv)를 사용합니다. NASA APOD 실습은 `NASA_API_KEY` 환경 변수나 실행 중 입력으로 키를 받습니다.

웹 실습은 [web/first_web.html](web/first_web.html)을 브라우저에서 엽니다. CSS와 JavaScript가 상대 경로로 연결되어 있으므로 `web/` 폴더 구조를 함께 유지합니다.

## 노션 정리본 달력

**📘 수업 정리 · 📊 통계 정리 · 📚 자습 · 🛠 프로젝트 · 🏭 견학 · 🎤 특강·비직무 교육**

날짜 또는 아이콘을 누르면 해당 노션 정리본이 열립니다. 프로젝트 기간(11월 25일~12월 15일)은 [팀 GitHub](https://github.com/posco-knda-da3-wafers)으로 연결됩니다.

### 2026년 9월

| 일 | 월 | 화 | 수 | 목 | 금 | 토 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
|  |  | 1 | 2 | 3 | 4 | 5 |
| 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| 13 | 14 | [15 📘](https://www.notion.so/3e249b7c93d781fc989bfea9dd5b5f67) | [16 📘](https://www.notion.so/3e249b7c93d781a4a5f2f3736dabeb76) | [17 📘](https://www.notion.so/3e249b7c93d781aab6b8c39444b6301e) | 18 [📘](https://www.notion.so/3e249b7c93d781feadb2f474e3ac5ef3) [🎤](https://www.notion.so/3df49b7c93d781db95e5f6ac7bbfd5da) | 19 |
| 20 | [21 📘](https://www.notion.so/3ff49b7c93d78109bddbdcb2050f425a) | [22 📘](https://www.notion.so/3e349b7c93d78149b8f1fac71f602123) | [23 🏭](https://www.notion.so/3e449b7c93d7815eba43d041c6775725) | 24 | 25 | 26 |
| 27 | [28 📘](https://www.notion.so/3e949b7c93d7819e9e97e5c0cf7cf2aa) | [29 📘](https://www.notion.so/3ea49b7c93d7812c8951f1561c71aaf7) | [30 📘](https://www.notion.so/3eb49b7c93d7816b84dee0a21991f344) |  |  |  |

### 2026년 10월

| 일 | 월 | 화 | 수 | 목 | 금 | 토 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
|  |  |  |  | [1 📘](https://www.notion.so/3ec49b7c93d7819abf7aececc9db90c8) | 2 [📘](https://www.notion.so/3ed49b7c93d7815abceece89bc81ac86) [🎤](https://www.notion.so/3ed49b7c93d781f585cadf24718bd659) | 3 |
| 4 | 5 | [6 📘](https://www.notion.so/3ef49b7c93d78112a119f33efb81c022) | [7 📘](https://www.notion.so/3ef49b7c93d7813f9c4cf8cc02689e1d) | [8 📘](https://www.notion.so/3ef49b7c93d781799e28efab0b00a820) | 9 | 10 |
| 11 | [12 🏭](https://www.notion.so/3ff49b7c93d78172a577c392ec7d0a8b) | [13 📘](https://www.notion.so/3f849b7c93d78179b457f1db947c7c6d) | [14 📘](https://www.notion.so/3fa49b7c93d781688692dc85fa8879e5) | [15 📘](https://www.notion.so/3fa49b7c93d7819dac02ef6e635530b0) | [16 📘](https://www.notion.so/3fb49b7c93d781559615d7ba1efc3793) | 17 |
| 18 | [19 🎤](https://www.notion.so/3fe49b7c93d781a6842dfd3176a96c41) | 20 | 21 | [22 📘](https://www.notion.so/40149b7c93d78122b1ffd8a305f5a775) | 23 [📘](https://www.notion.so/40249b7c93d78131b3eaf50d40636e96) [📊](https://www.notion.so/40249b7c93d78112b1b7f6d4fc628ec7) | 24 |
| 25 | [26 📘](https://www.notion.so/40549b7c93d781ab99f0e18f23c5b375) | [27 📘](https://www.notion.so/40749b7c93d7812788bcf9026f7f077c) | [28 📘](https://www.notion.so/40c49b7c93d781239ca4c33ce47f8dad) | [29 📚](https://www.notion.so/40849b7c93d781eea5e7c6da7a99f21c) | 30 | 31 |

### 2026년 11월

| 일 | 월 | 화 | 수 | 목 | 금 | 토 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | [2 📘](https://www.notion.so/40c49b7c93d781d29996e4f6dcace923) | [3 📘](https://www.notion.so/40e49b7c93d7812eb721f038f80c5b01) | [4 📘](https://www.notion.so/40e49b7c93d78178bd68dd366fedea62) | [5 📘](https://www.notion.so/41249b7c93d781e9abe6fc75caf29924) | [6 📘](https://www.notion.so/41249b7c93d781c58cd6ff17705106c6) | 7 |
| 8 | [9 📘](https://www.notion.so/41749b7c93d781cbb225d145b1cc322c) | [10 📘](https://www.notion.so/41749b7c93d7816c8147cbcfbbee45a6) | [11 📘](https://www.notion.so/41749b7c93d78116a8d7f2adf7b6fdf3) | [12 📘](https://www.notion.so/41749b7c93d781d4b936c149613f7fb5) | [13 📘](https://www.notion.so/41749b7c93d781e4beaadfb930e65908) | 14 |
| 15 | [16 📘](https://www.notion.so/41a49b7c93d7813a9e40f27edd5f5ba0) | [17 📘](https://www.notion.so/41b49b7c93d781139a0ff0670e5c6fa4) | [18 📘](https://www.notion.so/41c49b7c93d781f0b2d2ccc71a33a930) | [19 📘](https://www.notion.so/42249b7c93d781e2bfecf9f87fa8c742) | [20 📘](https://www.notion.so/42249b7c93d7813d8320e1876c20502f) | 21 |
| 22 | [23 📘](https://www.notion.so/42249b7c93d78183a245ee4eb0f003f6) | [24 📘](https://www.notion.so/43d49b7c93d781a897bad49bd42789fb) | [25 🛠](https://github.com/posco-knda-da3-wafers) | [26 🛠](https://github.com/posco-knda-da3-wafers) | [27 🛠](https://github.com/posco-knda-da3-wafers) | 28 |
| 29 | [30 🛠](https://github.com/posco-knda-da3-wafers) |  |  |  |  |  |

### 2026년 12월

| 일 | 월 | 화 | 수 | 목 | 금 | 토 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
|  |  | [1 🛠](https://github.com/posco-knda-da3-wafers) | [2 🛠](https://github.com/posco-knda-da3-wafers) | [3 🛠](https://github.com/posco-knda-da3-wafers) | [4 🛠](https://github.com/posco-knda-da3-wafers) | 5 |
| 6 | [7 🛠](https://github.com/posco-knda-da3-wafers) | [8 🛠](https://github.com/posco-knda-da3-wafers) | [9 🛠](https://github.com/posco-knda-da3-wafers) | [10 🛠](https://github.com/posco-knda-da3-wafers) | [11 🛠](https://github.com/posco-knda-da3-wafers) | 12 |
| 13 | [14 🛠](https://github.com/posco-knda-da3-wafers) | [15 🛠](https://github.com/posco-knda-da3-wafers) | [16 🎤](https://www.notion.so/43d49b7c93d781ceb6cadf76a33d254a) | [17 🎤](https://www.notion.so/43d49b7c93d781ceb6cadf76a33d254a) | [18 🏭](https://www.notion.so/43d49b7c93d781ab8cb9d6e5bf3a8c27) | 19 |
| 20 | [21 🎤](https://www.notion.so/43f49b7c93d781c3a35acd92c6f22840) | [22 🎤](https://www.notion.so/43f49b7c93d7819d9099c8502f2ea8ec) | [23 🎤](https://www.notion.so/43f49b7c93d7812ca77fe45780d6de2e) | 24 | 25 | 26 |
| 27 | 28 | 29 | 30 | 31 |  |  |

- 12월 16~17일 🎤 선후배 커뮤니케이션, 레고 실습 (위드오 대표 오ㅇㅇ 강사님)
- 12월 18일 🏭 포항제철소 견학
- 12월 21일 🎤 셀프브랜딩(이력서) 특강: 자기소개서와 면접 전략
- 12월 22일 🎤 심폐소생술 교육
- 12월 23일 🎤 기업이 바라는 인재상

## PDF·강의자료 저작권 안내

PDF·강의자료의 저작권은 각 권리자에게 있습니다. 이용·재배포는 원문 이용 조건과 권리자의 허용 범위를 따르며, 이 안내가 공개 배포 허락을 대신하지는 않습니다.
