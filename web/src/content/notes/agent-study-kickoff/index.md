---
title: Agent Study Portal Kickoff
summary: Markdown 기반 스터디 포털을 최소 비용으로 운영하기 위한 첫 구조 제안입니다.
author: 이원빈
week: 5
order: 1
updatedAt: 2026-04-16
tags:
  - markdown
  - gitlab-pages
  - study-portal
---

## 왜 이 구조로 시작하는가

이 프로젝트는 복잡한 CMS나 인증 서버를 붙이기보다, **GitLab 저장소에 Markdown을 추가하면 바로 읽을 수 있는 구조**로 시작하는 편이 맞습니다.

- 작성 권한은 GitLab 멤버십과 MR로 해결할 수 있습니다.
- 사이트는 정적 페이지라서 유지 비용이 작습니다.
- 주차별 노트와 멤버 소개를 같은 렌더러로 다룰 수 있습니다.

## 콘텐츠 작성 흐름

아래처럼 노트 폴더 하나를 만들고, 그 안에 Markdown과 이미지를 같이 두면 됩니다.

![AI agent study portal flow](./agent-loop.svg)

## 최소 운영 규칙

| 항목 | 권장 방식 |
| --- | --- |
| 노트 위치 | `web/src/content/notes/<slug>/index.md` |
| 작성자 소개 | `web/src/content/members/<member-id>.md` |
| 이미지 위치 | 노트와 같은 폴더 |
| 배포 | GitLab Pages |

## 다음 단계

1. 템플릿을 기준으로 멤버 소개와 주차별 노트를 늘린다.
2. 필요해지면 태그 또는 작성자별 필터를 추가한다.
3. 마지막에 GitLab CI 배포 파일만 얹으면 바로 Pages로 공개할 수 있다.
