# 티비티레스큐 홈페이지: 구조소식 · 입양 데이터 안내

홈페이지 개발을 맡아주신 분께 드리는 안내입니다.
처음 보셔도 이 문서 하나로 작업하실 수 있게 정리했습니다.

---

## 1. 한 줄 요약

**인스타그램 글을 홈페이지용으로 정리하는 일은 저희(티비티)가 자동으로 합니다.
개발자님은 정리된 파일을 읽어서 화면에 보여주기만 하시면 됩니다.**

```
인스타그램 (@tbt_rescue, @tbt_adopt)
      │  매일 Claude(AI)가 새 글을 읽고 정리
      ▼
이 저장소의 파일 2개 (rescue-news.json, adoption.json)   ← 티비티가 관리
      │  홈페이지가 읽어감
      ▼
홈페이지 구조소식 · 입양 페이지                          ← 개발자님 작업
```

인스타그램 API 연동, 캡션 해석, 사진 저장은 하실 필요가 없습니다. 모두 파일 안에 정리되어 있습니다.

---

## 2. 해주실 일

| # | 화면 | 내용 |
|---|---|---|
| 1 | 구조소식 목록 `/rescue-news` | 카드 목록 ([3-1](#3-1-목록-화면)) |
| 2 | 구조소식 상세 `/rescue-news/{id}` | 블로그형 글 ([3-2](#3-2-상세-화면)) |
| 3 | 입양·임보 목록 `/adoption` | 아이 카드 목록 ([4-1](#4-1-목록-화면)) |
| 4 | 입양·임보 상세 `/adoption/{id}` | 사진 갤러리 + 정보 + 신청 버튼 ([4-2](#4-2-상세-화면)) |
| 5 | 메인 "가족을 기다리는 아이들" | 카드 모양은 지금 그대로, 데이터만 `adoption.json`으로, 누르면 4번 상세로 |
| 6 | 관리자 노출 스위치 | 글마다 홈페이지에 보일지 말지 켜고 끄기 ([5](#5-관리자-노출-스위치)) |

---

## 3. 구조소식

데이터: **https://raymayray.github.io/tbt-feed/rescue-news.json** (브라우저에서 바로 열어보실 수 있습니다)

### 3-1. 목록 화면

**데스크탑**: 한 줄에 카드 4장. 카드는 정사각형 사진이고, 사진 위에 제목을 크게 얹습니다.

<img src="docs/rescue-list-desktop.jpg" width="720" alt="구조소식 목록 데스크탑"><br><sub>1280px 너비 화면을 캡처했습니다. README 폭에 맞춰 줄어 보입니다.</sub>

**모바일**: 한 줄에 카드 2장.

<img src="docs/rescue-list-mobile.jpg" width="300" alt="구조소식 목록 모바일"><br><sub>390px 너비 휴대폰 화면 캡처입니다.</sub>

**페이지**: 한 페이지에 12개씩 보여주고, 목록 아래 번호 버튼(‹ 1 2 ›)으로 넘깁니다. 최신 글이 1페이지 맨 앞에 옵니다.

| 화면에서 | 파일의 어느 값 |
|---|---|
| 카드 사진 | `cover` |
| 사진 위 큰 흰 글씨 | `cardTitle` |
| 사진 아래 한 줄 | `title` |
| 날짜 | `postedAt` |
| 카드를 누르면 | `/rescue-news/{id}` 로 이동 |

### 3-2. 상세 화면

영상(릴스)에서 자막이 바뀔 때마다 장면을 캡처해 두었습니다. 그 사진들을 **위에서 아래로 쭉 이어 붙이면** 블로그 글처럼 읽힙니다.

<img src="docs/rescue-detail-mobile.jpg" width="300" alt="구조소식 상세 모바일"><br><sub>390px 너비 휴대폰 화면 캡처입니다.</sub>

위에서 아래 순서:

1. 날짜 `postedAt`
2. 제목 `title`
3. 캡처 사진들 `frames[].image` 를 순서대로. 사진 안에 자막이 이미 있으니 `frames[].text` 는 화면에 쓰지 말고 이미지 `alt` 에만 넣어주세요 (시각장애인용 읽기, 검색용).
   - **사진을 자르지 말고 원래 비율 그대로** 보여주세요 (가로 꽉 채우고 높이는 자동). 릴스 캡처는 세로로 길어서, 정해진 비율로 자르면 아래쪽 자막이 잘립니다.
   - `videoUnavailable` 이 `true` 인 글은 인스타가 영상 파일을 주지 않는 릴스(저작권 음원)라 `frames` 에 표지 사진 1장만 들어 있습니다. 화면 구성은 똑같습니다.
4. 본문 `body[]` 를 한 항목씩 문단으로
5. 후원하기 박스: 버튼 링크 `https://online.mrm.or.kr/rwYE1EP`
6. "인스타그램에서 영상 보기" 링크: `instagramUrl`

### 3-3. 데이터 예시 (실제 파일에서 일부만)

```json
{
  "updatedAt": "2026-12-25T20:00:00+09:00",
  "items": [
    {
      "id": "DhUstB1ymLv",
      "postedAt": "2026-12-24",
      "title": "크리스마스이브, 전남 신안에서 작은 생명을 구조했습니다",
      "cardTitle": "크리스마스이브, 신안에서 구조한 크리스",
      "summary": "신안 바닷가를 떠돌다 2년간 줄에 묶여 살던 ...",
      "cover": "https://raymayray.github.io/tbt-feed/images/rescue/DhUstB1ymLv/7.jpg",
      "frames": [
        { "image": "https://.../DhUstB1ymLv/1.jpg", "text": "줄에 묶여 사는 작은 강아지 구조하러 신안에 갔습니다." }
      ],
      "body": ["몸무게가 겨우 5kg 정도인 작은 아이는 ...", "..."],
      "instagramUrl": "https://www.instagram.com/tbt_rescue/reel/DhUstB1ymLv/",
      "isVideo": true,
      "videoUnavailable": false
    }
  ]
}
```

---

## 4. 입양·임보

데이터: **https://raymayray.github.io/tbt-feed/adoption.json**

### 4-1. 목록 화면

**데스크탑**: 한 줄에 4장. **모바일**: 한 줄에 2장.

<img src="docs/adoption-list-desktop.jpg" width="720" alt="입양 목록 데스크탑"><br><sub>1280px 너비 화면을 캡처했습니다. README 폭에 맞춰 줄어 보입니다.</sub>

<img src="docs/adoption-list-mobile.jpg" width="300" alt="입양 목록 모바일"><br><sub>390px 너비 휴대폰 화면 캡처입니다.</sub>

**페이지**: 한 페이지에 12개씩 보여주고, 목록 아래 번호 버튼(‹ 1 2 ›)으로 넘깁니다. 최신 글이 1페이지 맨 앞에 옵니다.

| 화면에서 | 파일의 어느 값 |
|---|---|
| 카드 사진 | `images[0]` (첫 번째 사진) |
| 이름 | `name` |
| 그 아래 작은 글씨 | `basics.sex` · `basics.age` · `basics.weight` (예: 여 · 9개월 추정 · 5.7kg) |
| 사진 왼쪽 위 상태 표시 | `status` (값이 있을 때만. 예: 입양완료) |
| 카드를 누르면 | `/adoption/{id}` 로 이동 |

### 4-2. 상세 화면

입양을 고민하는 분이 **처음 화면에서 사진, 기본 정보, 신청 버튼을 한 번에 보도록** 하는 게 핵심입니다. 긴 설명은 그 아래로 내립니다.

**데스크탑**: 왼쪽에 사진, 오른쪽에 정보와 버튼

<img src="docs/adoption-detail-desktop.jpg" width="720" alt="입양 상세 데스크탑"><br><sub>1280px 너비 화면을 캡처했습니다. README 폭에 맞춰 줄어 보입니다.</sub>

**모바일**: 사진 → 정보 → 버튼 → 긴 설명 순서로 위에서 아래로

<img src="docs/adoption-detail-mobile.jpg" width="300" alt="입양 상세 모바일"><br><sub>390px 너비 휴대폰 화면 캡처입니다.</sub>

**윗부분 (처음 화면)**

- **맨 위, 사진보다 먼저: 상태 `status`** (값이 있을 때만, 눈에 잘 띄게). 인스타 캡션의 완료 해시태그를 그대로 옮긴 값입니다. 지금 들어 있는 값: `입양완료`, `출국완료`, `임보처이동완료`, `임보완료`. 없으면 `null`.

1. **사진 갤러리** `images[]`
   - 큰 사진 1장 + 그 아래 작은 사진(썸네일) 줄
   - 큰 사진은 자르지 말고 사진 전체가 보이게 (남는 부분은 배경색). 사진마다 비율이 달라 자르면 글씨나 얼굴이 잘립니다.
   - 썸네일을 누르면 큰 사진이 바뀜
2. 구분 표시: `type` 이 `"foster"` 면 **임보처 구함**, `"adopt"` 면 **입양 가족 구함**
3. 이름 `name`, 그 아래 급한 안내 `headline` (값이 있을 때만. 예: "릴레이임보처를 찾습니다")
4. 기본 정보 칸: 성별 `basics.sex` · 나이 `basics.age` · 몸무게 `basics.weight` · 중성화 `basics.neutered` (true면 "완료", false면 "안 함") · 구조된 곳 `basics.rescuedFrom` · 에너지 `basics.energy` · 품종 `basics.breed` (있을 때만)
5. 해시태그 `tags[]` (앞에 # 붙여서)
6. **버튼 3개**
   - 임시보호 신청하기 / 입양 신청하기 (나란히): 링크는 관리자 "사이트 공통 정보"의 임보 문의 URL, 입양 문의 URL
   - 후원하기 (아래 가로로 길게): `https://online.mrm.or.kr/rwYE1EP`

**아랫부분**

7. 소개 `story` (있을 때만). 줄바꿈(`\n`)이 들어 있을 수 있으니 줄바꿈을 살려서 보여주세요 (`white-space: pre-line`).
8. "임보자님이 전하는 {이름}" 제목 + `comment`
9. "생활 정보" 표: `life` 의 각 값을 아래 이름으로 한 줄씩. 게시물에 없는 항목은 값이 `null` 로 들어 있습니다. 모든 값이 `null` 이면 이 표는 통째로 숨겨주세요 (예전 게시물은 생활 정보 없이 `story` 에 글 전체가 들어 있습니다).

   | 키 | 화면 이름 | 키 | 화면 이름 |
   |---|---|---|---|
   | `walk` | 산책 매너 | `dogs` | 강아지와의 사회성 |
   | `potty` | 배변 | `bath` | 목욕·양치 |
   | `separation` | 분리불안 | `carsick` | 차 멀미 |
   | `mischief` | 저지레 | `kennel` | 켄넬 |
   | `people` | 사람과의 사회성 | `barking` | 짖음 |
   | | | `health` | 건강 |

10. 표 아래에 `extra[]` 의 `label` · `text` 를 같은 모양으로 이어서 (있을 때만. 예: 고양이, 아이들, 좋아하는 것)
11. "인스타그램 원문 보기" 링크 `instagramUrl`

### 4-3. 데이터 예시 (실제 파일에서 일부만)

```json
{
  "id": "DhXLPItEu5u",
  "postedAt": "2026-12-25",
  "type": "adopt",
  "status": null,
  "name": "콩순이",
  "headline": null,
  "story": null,
  "basics": { "sex": "여", "age": "9개월 추정", "weight": "5.7kg", "neutered": true, "rescuedFrom": "김해 방치견", "energy": "Lv 3" },
  "tags": ["사랑둥이", "애교쟁이", "순둥이그자체"],
  "life": { "walk": "산책 잘해요! ...", "mischief": "전혀 없음", "health": "...", "...": "..." },
  "extra": [],
  "comment": "정말 순둥이 그 자체예요. ...",
  "images": ["https://raymayray.github.io/tbt-feed/images/adoption/DhXLPItEu5u/1.jpg", "..."],
  "fosterAccount": "@tbt_kongsuni",
  "flags": ["구조된 곳은 캡션에 없어 대표 이미지 글자(#김해방치견)에서 읽음"],
  "instagramUrl": "https://www.instagram.com/tbt_rescue/p/DhXLPItEu5u/"
}
```

---

## 5. 관리자 노출 스위치

지금 관리자 "입양·임보 관리 / 구조소식 관리" 화면의 카드 목록을, 인스타 대신 위 파일에서 가져오도록 바꾸고, 카드마다 **노출 ON/OFF 스위치**를 붙여주세요. ON 인 글만 홈페이지에 보입니다.

- 글마다 `id` 가 있습니다. 인스타 게시물 고유 코드라 바뀌지 않습니다.
- `flags` 는 Claude가 정리하면서 "사람이 확인해 보세요"라고 남긴 메모입니다 (예: 이미지와 캡션의 몸무게가 다름).

---

> 지금 들어 있는 데이터는 2021년 12월부터 2026년 12월까지 인스타그램 게시물로 만든 데이터입니다 (구조소식 201개, 입양·임보 134마리).
> 사진은 모두 WebP(`.webp`) 형식입니다. 아래 예시 JSON의 `.jpg` 주소는 형식 설명용입니다.
> 화면 캡처는 이해를 돕기 위한 예시이고, 글꼴과 색은 홈페이지 디자인 시안을 따라주세요.
