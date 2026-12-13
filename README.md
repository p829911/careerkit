# careerkit (가칭)

실제 작업 기록(로컬 git, GitHub PR, 내가 준 문서)으로 **경력기술서 · 포트폴리오 페이지 · 예상 면접 질문 · 공부 노트 · Anki 카드**를 만드는 에이전트 스킬.
Claude Code · Hermes · Codex 등 스킬을 읽는 에이전트에서 쓴다. 서버 없음, 원본은 내 PC에만.

## 설치
```bash
# Claude Code
ln -s "$PWD/careerkit" ~/.claude/skills/careerkit
# Hermes
ln -s "$PWD/careerkit" ~/.hermes/skills/productivity/careerkit
```
에이전트에게 "내 작업 기록으로 이력서랑 면접 준비 해줘"라고 하면 `SKILL.md` 순서대로 진행한다.

## 구성
- `SKILL.md` — 진행 순서(동의 → 수집 → 근거 표 → 빈칸 인터뷰 → 렌더 → 맞춤본 → 면접 준비)
- `scripts/collect_git.py` · `collect_github.py` — 내 커밋·PR 메타데이터 수집(코드 본문은 안 읽음)
- `scripts/redact.py` · `purge.py` — 민감값 가리기, 원본 삭제
- `scripts/render.py` — `evidence.json` → `resume.md` + `portfolio.html`(출처 없는 수치·설명 못 하는 항목 자동 제외)
- `scripts/interview.py` — `interview.json` → 질문지·Anki TSV·학습 계획, 연습 기록과 간단 간격 반복
- `references/` — 근거 표 형식, 한국 개발자 이력서 쓰는 법, 면접 질문·노트 규칙
- `templates/evidence.example.json` — 예시

요구: Python 3.9+, git, (GitHub 수집 시) gh CLI 로그인.

## 원칙
없는 경험·수치를 만들지 않는다 · 합격 확률 같은 근거 없는 숫자를 내지 않는다 · 사내 원문을 산출물에 넣지 않는다 · 면접 중 실시간 보조는 하지 않는다.
설계 배경: `../docs/DESIGN.md`, 조사: `../research/`.
