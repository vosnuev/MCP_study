---
title: Study Note Template
summary: Markdown 기반 스터디 노트를 추가할 때 사용하는 기본 템플릿입니다.
order: 2
updatedAt: 2026-04-16
---

## 사용 방법

새 노트는 `web/src/content/notes/<slug>/index.md`로 만들고, 관련 이미지는 같은 폴더에 같이 둡니다.

```md
---
title: 노트 제목
summary: 2~3줄 요약
author: 작성자 이름
week: 5
updatedAt: 2026-04-16
tags:
  - agents
  - memory
---

## 핵심 질문

이번 글에서 답하려는 질문

## 정리

- 핵심 포인트 1
- 핵심 포인트 2

## 참고 이미지

![다이어그램 설명](./diagram.svg)
```

## 이미지 포함 가능 여부

가능합니다. 현재 구현은 아래 두 경우를 지원합니다.

| 방식 | 예시 | 비고 |
| --- | --- | --- |
| 같은 폴더의 로컬 이미지 | `![설명](./diagram.svg)` | 가장 권장 |
| 외부 URL 이미지 | `![설명](https://...)` | 외부 의존성 있음 |
