---
name: careerkit
description: "Use when writing a dev resume, portfolio, or interview prep from real work."
version: 0.1.0
license: MIT
metadata:
  hermes:
    tags: [resume, portfolio, interview, career, korean]
---

# careerkit — 활동 기록으로 이력서·포트폴리오·면접 준비

실제 한 일(로컬 git·GitHub PR·사용자가 준 문서·기존 이력서)을 근거로
경력기술서(`resume.md`), 포트폴리오(`portfolio.html`), 예상 면접 질문·공부 노트·Anki 카드를 만든다.
**모든 문장은 근거가 있어야 한다. 없는 경험·수치는 만들지 않는다.**

스크립트는 Python 표준 라이브러리 + `git`·`gh`만 쓴다. 경로의 `SK`는 이 SKILL.md가 있는 폴더(절대 경로로 바꿔 실행).
작업 폴더 기본값 `~/careerkit/` (`raw/` 수집 원본, `evidence.json` 근거 표, `out/` 산출물).

## 0. 시작 고지와 동의 (건너뛰지 않는다)
사용자에게 짧게 알리고 고르게 한다:
- 무엇을 읽을지: 로컬 폴더(어느 경로), GitHub(공개만 / 비공개 포함), 기존 이력서 파일, 노션·문서 내보내기.
- **회사 비공개 저장소는 기본 제외.** 넣으려면 회사 보안 규정을 사용자가 확인했는지 묻고, 가릴 사내 고유명사(고객사·내부 프로젝트명)를 받는다.
- 원본은 이 PC에만 남고, 문장 작성에는 지금 쓰는 AI 모델이 쓰인다는 것.
- 끝나면 `python3 SK/scripts/purge.py`로 원본을 지울 수 있다는 것.
고른 내용을 `~/careerkit/sources.md`에 적어 둔다.

## 1. 수집
**셸·git이 없는 환경(claude.ai 등)**: 사용자에게 자기 PC에서 아래 `collect_git.py`를 돌려 나온 `git.json`, 또는 기존 이력서·`git log --author=<이메일> --format='%ad %s' --date=short` 출력을 올려 달라고 한다. 올라온 파일로 2단계부터 진행하고, 산출물은 파일로 돌려준다.

```bash
python3 SK/scripts/collect_git.py --root <폴더> [--repo <경로>] [--author <이메일>] [--exclude <회사저장소>] [--since 2022-01-01]
python3 SK/scripts/collect_github.py [--include-private] [--exclude-owner <회사조직>]
python3 SK/scripts/redact.py --term <사내명> ... --keep <공개해도 되는 본인 이메일>
```
수집 결과 요약(저장소 수, 기간, 언어)을 보여주고 빠진 것·빼야 할 것을 확인한다.

## 2. 근거 표 만들기 (`~/careerkit/evidence.json`)
형식: [references/evidence-schema.md](references/evidence-schema.md). 예시: `templates/evidence.example.json`.
1. 커밋 제목·PR·경로를 **프로젝트 단위로 묶는다**(저장소 ≠ 프로젝트. 한 저장소 안 여러 프로젝트, 여러 저장소가 한 프로젝트일 수 있다). 기간은 활동 월로.
2. 프로젝트마다 문제 → 한 일 → 결과 초안. 문장마다 근거(SHA·PR URL)를 `sources`에.
3. `stack`은 그 프로젝트 diff 언어·의존성에서 확인된 것만.
4. 자동화·봇·AI 에이전트가 만든 커밋 비중이 크면 사용자에게 알리고, 커밋 수를 성과처럼 쓰지 않는다.
5. 기존 이력서가 있으면 사실 기준으로 함께 쓰되, 기록과 다르면 사용자에게 묻는다.

## 3. 빈칸 인터뷰 (지어내지 않고 묻는다)
프로젝트별로 기록만으로 알 수 없는 것을 **한 번에 3~5개씩** 묻는다:
왜 시작했나 / 팀 규모와 내 범위 / 결과 수치와 측정 방법 / 버린 대안 / 지금이라면 바꿀 것 / **면접에서 이 부분을 설명할 수 있나**.
- 답이 없으면 수치 없이 "바뀐 상태"로 쓴다. 추정은 "약"으로.
- 설명 못 한다고 하면 `explainable: false` → 렌더에서 빠지고 면접 '지뢰' 질문으로 간다.
한국식 쓰는 법: [references/resume-guide-ko.md](references/resume-guide-ko.md).

## 4. 렌더
```bash
python3 SK/scripts/render.py --check-only     # 출처 없는 수치·설명 불가 항목 경고
python3 SK/scripts/render.py                  # out/resume.md, out/portfolio.html
```
경고는 사용자에게 보여주고 고친 뒤 다시 돌린다. 템플릿·디자인은 렌더러가 정한다(매번 새로 만들지 않는다).
PDF가 필요하면 `portfolio.html`을 브라우저에서 인쇄(인쇄용 스타일 포함).

## 5. 채용공고 맞춤 (공고가 있을 때)
마스터 `evidence.json`은 그대로 두고 `tailored/<회사>.json`으로 복사한다.
키워드 3분류(이미 있음 / 근거는 있는데 이력서에 없음 / 정말 없음) → 순서 조정 → 바꾼 문장을 전·후·이유로 최대 8개씩 보여주고 고른 것만 적용.
`render.py --evidence tailored/<회사>.json --out out/<회사>`.

## 6. 면접 준비
형식·규칙: [references/interview-guide.md](references/interview-guide.md).
1. evidence의 프로젝트·수치마다 질문 유형(소유권·원리·왜·트레이드오프·수치·장애·확장·회고·협업)으로 질문 + 꼬리 사다리, 의도, 근거, 답변 뼈대(불릿, 완성 문장 금지)를 `~/careerkit/interview.json`에 쓴다. 공고가 있으면 우선순위 4분류(지뢰·반드시 깊게·약점·가산점).
2. 질문에 나온 기술 개념마다 `out/interview/notes/<주제>.md` 공부 노트(3문장 요약·내 프로젝트에서는·답변 뼈대·꼬리질문·모르면 이렇게·출처). 기술 사실은 공식 문서로 확인해 링크.
3. `python3 SK/scripts/interview.py build` → `questions.md`, `cards.tsv`(Anki: 파일 → 가져오기), `plan.md`(면접일 역산).
4. 연습: `interview.py next`로 뽑아 한 번에 하나씩 묻고, 답을 듣고 막힌 단계와 볼 노트를 알려 준 뒤 `interview.py log <id> <again|hard|good|easy> --stuck <단계>`.

## 7. 마무리
산출물 경로를 알려주고, 원본(`raw/`)을 지울지 묻는다. 계속 쓸 거면 매주 수집해 `brag.md`에 이번 주 한 일을 3줄씩 쌓아 두라고 권한다(이직할 때 기억이 안 나는 문제를 막는다).

## 하지 말 것
- 없는 경험·수치, 팀 성과를 내 것으로, 공고 키워드 끼워 넣기.
- 합격 확률·ATS 점수 같은 근거 없는 숫자.
- 사내 원문(코드·메신저)을 산출물에 넣기. 산출물엔 무엇을 왜 했는지만.
- 면접 중 실시간 답변 보조.
- NC·GPL·라이선스 없는 남의 코드·질문 은행 복사.
