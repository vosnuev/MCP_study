---
title: Member Profile Template
summary: 스터디 참여자 소개 페이지를 추가할 때 복사해서 쓰는 최소 템플릿입니다.
order: 1
updatedAt: 2026-04-16
---

## 사용 방법

아래 내용을 복사해서 `web/src/content/members/<member-id>.md` 파일로 저장하면 됩니다.

```md
---
title: 홍길동
summary: 어떤 주제를 중심으로 공부하는지 한 줄 설명
role: Study Member
order: 10
updatedAt: 2026-04-16
tags:
  - rag
  - prompt-engineering
---

## 소개

자기소개 한두 문단

## 관심 있는 축

- 관심사 1
- 관심사 2

## 이번 스터디에서 다루고 싶은 것

간단한 목표 정리
```

## 팁

- 파일 이름은 영어 slug로 두는 편이 라우팅에서 다루기 쉽습니다.
- `tags`는 검색이나 필터가 필요해질 때 그대로 재사용할 수 있습니다.
