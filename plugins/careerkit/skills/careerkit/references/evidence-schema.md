# 근거 표(evidence.json) 형식

이력서·포트폴리오·면접 질문이 모두 이 파일 하나에서 나온다. **마스터는 덮어쓰지 않는다** — 회사별 맞춤본은 `tailored/<회사>.json`으로 복사해서 고친다.

```json
{
  "updated": "2026-12-13",
  "person": {
    "name": "이름",
    "headline": "한 줄 소개 — 무엇을 더 잘하는 사람인지",
    "summary": "3~4문장. 주로 한 일, 강점, 최근 관심",
    "contacts": {"email": "...", "github": "https://...", "blog": "https://..."}
  },
  "skills": [{"group": "언어", "items": ["Kotlin", "Python"]}],
  "experience": [{
    "org": "회사", "role": "직무", "period": "2022.04 ~ 현재", "summary": "담당 범위 한 줄",
    "projects": [ <프로젝트> ]
  }],
  "side_projects": [ <프로젝트> ],
  "education": ["..."],
  "certs": ["..."]
}
```

## 프로젝트
| 키 | 내용 |
|---|---|
| `id` | 영문 slug. 면접 질문의 `project_id`와 연결 |
| `title` | 무엇을 바꿨는지 드러나는 제목("배차 엔진 분리와 큐 지연 개선") |
| `period`, `role` | 기간, 역할(팀 규모와 **내 범위**) |
| `stack` | 이 프로젝트에서 **직접 쓴** 기술만 (diff 언어 통계·의존성으로 확인) |
| `problem` / `action` / `result` | 문제 → 한 일 → 결과. "A를 B 방법으로 해서 C가 됐다" |
| `metrics[]` | `{value, label, source}`. **source가 없으면 렌더러가 뺀다.** source = PR URL·커밋 SHA·대시보드 캡처·"본인 확인(측정 방법: …)" |
| `sources[]` | 근거 링크·SHA. 하나 이상 |
| `confidence` | `verified`(기록으로 확인) / `user`(본인 답변) / `unverified` |
| `explainable` | 면접에서 설명할 수 있나. `false`면 이력서·포트폴리오에서 뺀다 |
| `link` | 결과물(스토어·사이트·데모) |

## 규칙
- 팀 성과와 내 기여를 섞지 않는다. 커밋 작성자·PR 작성자로 내 범위를 확인한다.
- 커밋 수·잔디 같은 활동량은 성과로 쓰지 않는다(부록 정도).
- 기억 안 나는 수치는 지어내지 말고 "바뀐 상태"로 쓰거나 "약 N"으로 쓰고 source에 근거를 적는다.
- `python3 scripts/render.py --check-only`로 점검한 뒤 렌더한다.

## 포트폴리오 근거 링크
- 포트폴리오는 `sources` 중 **남이 열 수 있는 주소만** "근거" 링크로 건다. 기본은 본인 GitHub(`person.contacts.github`)로 시작하는 주소만.
- 회사 비공개 저장소·사내 노션 링크는 채용 담당자가 열 수 없고 내부 저장소 이름·PR 번호만 드러나므로 걸지 않는다. 공개 블로그 글 등을 더 걸려면 최상위에 `"public_link_prefixes": ["https://github.com/me/", "https://me.tistory.com/"]`.
- `role`·`period` 등 화면에 나가는 칸에 "확인 필요·본인 답변·TODO" 같은 작업 메모가 남아 있으면 `render.py`가 오류로 멈춘다. 확인 여부는 `confidence`에만 적는다.

## 짧은 제출본
마스터는 그대로 두고 사본(`evidence.제출용.json` 등)에서 덜 중요한 프로젝트에 `"brief": "한 문장 요약"`을 넣으면 제목·기간과 한 줄로만 나온다. 핵심 4~6개만 문제·한 일·결과로 펼친다. 포트폴리오 HTML은 A4 인쇄용 스타일이 있어 브라우저 인쇄로 PDF를 만들 수 있다.
