# careerkit

실제 작업 기록(로컬 git, GitHub PR, 내가 준 문서)으로 **경력기술서 · 포트폴리오 페이지 · 예상 면접 질문 · 공부 노트 · Anki 카드**를 만드는 Claude 스킬/플러그인.
서버 없음. 수집한 원본은 내 PC에만 남는다. 근거(커밋·PR) 없는 문장과 수치는 쓰지 않는다.

*Build a developer resume, portfolio and interview prep from your real work history (git, GitHub PRs). Local-first, evidence-backed. Korean-first output.*

## 설치

### Claude Code (플러그인)
```
/plugin marketplace add p829911/careerkit
/plugin install careerkit@careerkit-p829911
```
셸에서는 `claude plugin marketplace add p829911/careerkit && claude plugin install careerkit@careerkit-p829911`.

### Claude Code (스킬만)
```bash
git clone https://github.com/p829911/careerkit
ln -s "$PWD/careerkit/plugins/careerkit/skills/careerkit" ~/.claude/skills/careerkit
```

### claude.ai
[Releases](https://github.com/p829911/careerkit/releases)의 `careerkit-skill.zip`을 설정 → 기능(Skills)에서 업로드.
claude.ai는 내 PC의 git·GitHub에 접근하지 못하므로, 내 PC에서 수집 스크립트를 돌려 나온 `git.json`이나 기존 이력서를 대화에 올려서 쓴다.

## 쓰는 법
"내 작업 기록으로 이력서랑 면접 준비 해줘"라고 하면 순서대로 진행한다(Claude Code에선 `/careerkit:careerkit`로도 시작).

1. 무엇을 읽을지 고른다 — 회사 비공개 저장소는 기본 제외
2. 수집: 내 커밋·PR 메타데이터(코드 본문은 안 읽음), 민감값 자동 가림
3. 근거 표 `evidence.json`: 프로젝트별 문제 → 한 일 → 결과 + 출처
4. 빈칸 질문: 기록으로 모르는 수치·역할·이유는 지어내지 않고 물어본다
5. `resume.md` + `portfolio.html` 렌더 (출처 없는 수치·설명 못 하는 항목 자동 제외)
6. 채용공고 맞춤본(키워드 3분류: 이미 있음 / 근거는 있는데 빠짐 / 정말 없음)
7. 면접 준비: 프로젝트별 꼬리질문 사다리, 공부 노트(공식 문서 출처), Anki 카드, 면접일 역산 계획, 연습 기록·간격 반복

결과물은 `~/careerkit/`에 생긴다. 원본 삭제: `python3 scripts/purge.py`.

## 구성
```
plugins/careerkit/
  .claude-plugin/plugin.json
  skills/careerkit/
    SKILL.md
    scripts/      collect_git · collect_github · redact · purge · render · interview
    references/   근거 표 형식 · 한국 개발자 이력서 쓰는 법 · 면접 질문·노트 규칙
    templates/    evidence.example.json
docs/             설계(개인정보) · 도구 조사 보고서 2건
```
요구: Python 3.9+, git, (GitHub 수집 시) `gh` 로그인. 외부 패키지 없음.

## 원칙
- 없는 경험·수치, 팀 성과를 내 것으로 쓰지 않는다.
- 합격 확률·ATS 점수 같은 근거 없는 숫자를 내지 않는다.
- 사내 원문(코드·메신저)을 결과물에 넣지 않는다.
- 면접 중 실시간 답변 보조는 하지 않는다. 사전 준비 전용.
- 다른 프로젝트 코드는 가져오지 않았다. 조사한 도구 목록과 라이선스는 `docs/research-*.md`.

## 라이선스
MIT
