# 이력서·포트폴리오 자동 작성 도구 비교 — 가져올 기능 고르기

- 작성일: 2026-12-13
- 목적: "GitHub·로컬 git·Notion 활동 기록 → 경력기술서/이력서/포트폴리오" 로컬 우선 skill을 만들기 전에, 기존 도구에서 쓸 만한 기능과 피해야 할 패턴을 고른다.
- 방법: GitHub API(`gh api repos/...`)로 스타 수·SPDX 라이선스·마지막 push 날짜를 확인했다(2026-12-13 기준). README와 LICENSE 파일은 직접 읽었다. SaaS는 공식 페이지·고객센터·기사를 `web_extract`로 확인했다. **아래 링크는 모두 실제로 열어서 확인한 것만 넣었다.**
- 라이선스 표기
  - ✅ 코드 재사용 가능: MIT, Apache-2.0(고지 유지 조건)
  - ⚠️ 카피레프트: GPL-3.0, AGPL-3.0. 섞으면 우리 코드도 같은 라이선스로 공개해야 하므로 아이디어만 참고한다.
  - ⛔ 비상업: CC BY-NC. 상업적 사용 금지라서 코드·프롬프트를 복사하지 않는다.
  - ❓ 라이선스 없음 또는 NOASSERTION. 기본값이 "All rights reserved"이므로 복사하지 않는다.

---

## 1. 오픈소스 — 이력서 빌더·렌더러·AI 테일러링

| 도구 | 형태 | 라이선스 | 입력 | 출력 | 눈에 띄는 기능 | 약점 |
|---|---|---|---|---|---|---|
| [Reactive Resume](https://github.com/reactive-resume/reactive-resume) (★46.6k, 활발) | 웹앱 (셀프호스트 가능) | ✅ MIT | 직접 입력, 기존 이력서 import | PDF·Word·Markdown·JSON, 공개 링크 | 18개 템플릿과 "ATS-safe" 필터, 채용공고 키워드 매칭, "ATS가 읽는 텍스트" 미리보기, 이름 붙인 버전·복원, 지원 현황 보드, MCP 서버 | 활동 데이터에서 내용을 자동으로 뽑지 못하고, 내용은 사람이 써야 함 |
| [Resume-Matcher](https://github.com/srbhr/Resume-Matcher) (★29.6k) | 로컬 웹앱 (FastAPI + Next.js + SQLite), MCP | ✅ Apache-2.0 | 마스터 이력서 PDF/DOCX + JD | 맞춤 PDF, 커버레터 | 테일러링 프롬프트가 마스터 이력서에 **없는 스킬·도구·회사·수치를 추가하지 못하게 막음**. ATS 점수는 LLM 없이 순수 코드로 계산(키워드 40%, 스킬 20%, 직함 15%, 섹션 15%, 날짜 10%). "이미 가진 키워드 vs 빠진 키워드" 구분. pdfminer로 PDF 역추출 검사. Ollama 지원 | 입력이 기존 이력서라서 근거 데이터(커밋 등)와 연결되지 않음 |
| [RenderCV](https://github.com/rendercv/rendercv) (★18.1k) | Python CLI | ✅ MIT | YAML | PDF (Typst 조판) | 이력서를 코드처럼 관리. git으로 버전 관리하고 내용과 서식을 분리 | AI 기능 없음, 한국식 경력기술서 템플릿 없음 |
| [YAMLResume](https://github.com/yamlresume/yamlresume) (★1.6k) | npm CLI, GitHub Action | ✅ MIT | YAML (스크린샷 → YAML AI import) | PDF·HTML·Markdown·DOCX | 엄격한 스키마로 날짜 오류 등을 "제출 전에 시끄럽게" 잡음. 13개 로케일, CI 빌드 | 내용 생성 기능은 약함 |
| [JSON Resume](https://github.com/jsonresume/jsonresume.org) (모노레포, 구 [resume-schema](https://github.com/jsonresume/resume-schema) ★2.4k) | 스키마, CLI, 테마 레지스트리 | ✅ MIT | resume.json | HTML/PDF (테마) | 사실상 표준인 이력서 데이터 스키마. 생태계 연동(LinkedIn exporter, gitconnected export 등) | 스키마가 서구식이라 "프로젝트 단위 경력기술서" 구조가 약함 |
| [linkedin-to-json-resume](https://github.com/JMPerez/linkedin-to-json-resume) (★383) | 웹 도구 | ✅ MIT | LinkedIn export | JSON Resume | 기존 프로필을 표준 스키마로 이관 | LinkedIn에 의존 |
| [OpenResume](https://github.com/xitanggg/open-resume) (★9.0k, 2024년 이후 정체) | 브라우저 전용 웹앱 | ⚠️ AGPL-3.0 | 직접 입력, PDF import(파서) | PDF | 데이터가 브라우저 밖으로 나가지 않음, 실시간 미리보기, 이력서 파서 | AGPL, 미국식 1페이지 전제 |
| [JadeAI](https://github.com/LingyiChen-AI/JadeAI) (★2.0k) | 데스크톱(mac/win) + Docker | ✅ Apache-2.0 | 직접 입력, 기존 이력서 | 다중 포맷, 50개 템플릿 | 로컬 우선 데스크톱 앱(계정 불필요), AI 최적화, 모의면접 | 활동 데이터와 연결되지 않음 |
| [JobPilot](https://github.com/jlifeng/JobPilot) (★149) | 데스크톱 | ✅ Apache-2.0 | 이력서 + JD | 이력서 | JD 매칭과 모의면접 통합 | 소규모 프로젝트 |
| [resume-lm](https://github.com/olyaiy/resume-lm) (★334, **archived**) | Next.js 웹앱 | ⚠️ AGPL-3.0 | 이력서 + JD | 맞춤 이력서 | 기본/맞춤 이력서 2단 구조 | 보관(archived) 상태, AGPL |
| [react-ultimate-resume](https://github.com/welovedevs/react-ultimate-resume) (★2.1k) | React 컴포넌트 | ⚠️ AGPL-3.0 | JSON Resume | 개발자용 웹 이력서 | 개발자 친화적인 카드형 웹 이력서 | AGPL |
| [Awesome-CV](https://github.com/posquit0/Awesome-CV) (★29.1k) | LaTeX 템플릿 | LPPL-1.3c (템플릿 재사용 가능, 수정본 배포 조건 있음) | LaTeX | PDF | 한국 개발자도 많이 쓰는 조판 | LaTeX 진입 장벽 |
| [latex_resume_template_kor](https://github.com/changh95/latex_resume_template_kor) (★577) | LaTeX 템플릿 | ✅ MIT | LaTeX | PDF | **한국어 이력서와 경력기술서** 템플릿 | 템플릿일 뿐 |
| [resume-nextjs](https://github.com/uyu423/resume-nextjs) (★357) | Next.js 정적 사이트 | ✅ MIT | 코드 내 데이터 | 정적 HTML 이력서 | 한국 개발자 웹 이력서 관행(GitHub Pages 배포) | 수동 작성 |

## 2. 오픈소스 — 활동 기록 → 성과 문서 (brag document / standup / GitHub 포트폴리오)

우리 아이디어와 가장 가까운 축이다. 대부분 작고 미성숙해서 **빈자리가 크다**.

| 도구 | 형태 | 라이선스 | 입력 | 출력 | 눈에 띄는 기능 | 약점 |
|---|---|---|---|---|---|---|
| [git-standup](https://github.com/nilbuild/git-standup) (★7.9k) | 셸 CLI | ✅ MIT | 로컬 git (하위 폴더의 여러 repo) | 터미널 텍스트 | 여러 repo를 한 번에 훑고 작성자·기간 필터 지원. 요구사항은 "좋은 커밋 메시지" 하나 | 요약·서술 없이 커밋 나열만 함 |
| [bragbot](https://github.com/naamanu/bragbot) (★8) | npm CLI + 데몬 | ✅ MIT | 로컬 git 히스토리 | brag 문서 Markdown | `--since/--until/--author` 옵션, **백그라운드 데몬이 매일 자동 수집** | 커밋 → 성과 해석이 얕음 |
| [reflect](https://github.com/bostonaholic/reflect) (★37) | Node CLI | ✅ MIT | GitHub API (merged PR, closed issue, **PR 리뷰**) | Markdown 4종 (기여 목록·리뷰 리포트·요약·brag 문서) | PR 리뷰 기여까지 집계. README에 "GitHub에 안 보이는 glue work(멘토링·문서·협업)도 중요하다"는 경고를 둠 | OpenAI 고정, GitHub 전용 |
| [bovem/brag](https://github.com/bovem/brag) (★23) | CLI | ✅ MIT | 수동 일일 기록 | brag 문서 | 매일 한 줄 저널링 → 요약 | 자동 수집 없음 |
| [michael-marcal/brag](https://github.com/michael-marcal/brag) (★8) | Claude Code 에이전트 | ❓ 없음 | 대화형 인터뷰 | 날짜별 brag 항목 | **인터뷰 → 초안 에이전트 → 리뷰어 에이전트 → 수치가 빠지면 되묻기** 루프 | 라이선스 없음 |
| [gitfolio](https://github.com/imfunniee/gitfolio) (★6.9k, **archived**) | npm CLI | ⚠️ GPL-3.0 | GitHub 사용자명 | 정적 포트폴리오 사이트 + 블로그 | 포크 포함 여부와 정렬 기준(star/updated) 옵션 | 저장소 목록 나열 수준, 보관됨 |
| [GitHub Résumé](https://github.com/resume/resume.github.com) (★62.9k, 2023 정체) | 웹 | ❓ 없음 | 공개 GitHub 활동 | 웹 이력서 | 옵트인(star로 동의), 언어·repo 통계 | 통계 위주라 서술이 없음 |
| [gitconnected Resume Builder](https://gitconnected.com/resume-builder) | SaaS (참고로 여기 둠) | 상용 | GitHub import | PDF·JSON Resume·웹 링크 | GitHub 갱신 시 이력서도 갱신되고 JSON Resume로 export | 활동의 "의미"까지 해석하지는 않음 |

## 3. Claude skill / MCP / 에이전트형 도구

| 도구 | 형태 | 라이선스 | 입력 | 출력 | 눈에 띄는 기능 | 약점 |
|---|---|---|---|---|---|---|
| [claude-code-job-tailor](https://github.com/javiera-vasquez/claude-code-job-tailor) (★177) | Claude Code 에이전트 3개 + `/tailor` | ⛔ **CC BY-NC 4.0** (LICENSE 원문 확인) | YAML 마스터 경력 + JD (텍스트/URL/PDF) | 맞춤 PDF, 커버레터 | 요구사항을 **가중치로 순위화**한 뒤 관련 성과를 자동 선택. 회사별 폴더로 반복 수정 | 비상업 라이선스라서 코드·프롬프트 복사 금지. 아이디어만 참고 |
| [reactive-resume/skills](https://github.com/reactive-resume/skills) (★5, 신규) | Agent Skills 32개 (Claude/Codex/Cursor) | ✅ MIT | 붙여넣기 또는 Reactive Resume MCP | 텍스트·표·JSON | **"Truthful by design"**: 회사·날짜·숫자·결과를 지어내지 않음. 추정치는 "약"으로 남기고, 학습·계획·팀 기여를 개인 성과와 분리. `accomplishment-inventory`(근거 은행), `resume-bullet-writer`(실제 수치나 정직한 범위를 물어봄), 직군별 가이드 14개 | 활동 로그를 수집하지 않고, 사람이 기억해서 말하는 데 의존 |
| [anthropics/skills](https://github.com/anthropics/skills) (★207k) | 공식 Agent Skills | README 기준 다수 Apache-2.0 (docx/pdf/pptx/xlsx 포함). repo 단위 SPDX는 없어서 **스킬별 LICENSE 확인 필요** | — | DOCX/PDF 생성 | 이력서 전용은 아니지만 DOCX/PDF 출력 레퍼런스 | 이력서 로직 없음 |
| [awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills) → `tailored-resume-generator` | 큐레이션 + SKILL.md 1개 | ❓ repo 라이선스 없음 | JD + 경력 | 맞춤 이력서 | 단일 SKILL.md로 JD 분석 → 강조 | 얕음, 라이선스 없음 |
| [vibe-resume-skill](https://github.com/KevinYoung-Kw/vibe-resume-skill) (★115) | Agent Skill (중국어) | ⛔ **CC BY-NC 4.0** | `raw.data.yaml`(전체 경력) + JD | 1페이지 HTML/PDF (12개 템플릿) | **raw(전체) → JD별 resume.data.yaml로 "복사"만 하고 raw에서는 삭제하지 않음**. 먼저 사실을 확인하고 어떤 경험을 골랐는지 보여줌. AI가 템플릿을 새로 발명하지 못하게 막음 | 비상업 라이선스 |
| [cv-claw](https://github.com/farhan0167/cv-claw) (★4) | CLI + Claude Skill | ✅ MIT | PDF·스크린샷·JD | 단일 HTML (→ PDF) | 내용(JSON 스키마 검증)과 템플릿(Jinja2+CSS)을 분리하고 명령 한 번으로 렌더 | 초기 단계 |
| [IT-Resume-MCP](https://github.com/doyeonjeong/IT-Resume-MCP) (★2) | npm MCP 서버 (한국어) | ✅ MIT | `~/.resume-mcp/profile.json` + JD | Markdown 이력서 | **로컬 전용**(DB·텔레메트리 없음, Ollama면 완전 오프라인). `analyze_jd → match_profile_to_jd → generate_resume_bullets → generate_resume_markdown`처럼 단계를 나눠 중간에 사람이 개입할 수 있음 | 프로필은 수동 작성 |
| [jobstack](https://github.com/thesun4sky/jobstack) (★248) | Claude Code 스킬 16개 (한국어) | ✅ MIT | 로컬 파일 스캔 (이력서·자소서·공고·포트폴리오) | 첨삭, 전략, 면접 | `/auto`가 폴더를 스캔해 다음 스킬로 라우팅. 한국 취업 특화(NCS, 연봉 실수령 스크립트, 채용서류 반환 법조문), 공통 가드레일 | 첨삭 중심이라 원천 데이터에서 생성하지 않음 |
| [cicerone](https://github.com/svy04/cicerone) (★3) | Claude Code/Codex 명령줄 도구 (한국어) | ⚠️ GPL-3.0 | 설정 + 이력서 + 공고 | 자소서·경력기술서·지원 트래커 | 공채/수시 판정, **경력기술서를 이력서와 별도 문서로 생성**, 채용절차법 금지 항목 경고, 자소서 문항별로 어떤 경험을 근거로 썼는지 표시 | GPL |
| [rxtech-lab/resume-mcp](https://github.com/rxtech-lab/resume-mcp) (★3) | Go MCP + REST | ❓ 없음 | MCP 도구 호출 | HTML 미리보기 | 이력서·템플릿 CRUD, 복제 | 라이선스 없음 |
| [ChatResume-mcp](https://github.com/YOOTeam/ChatResume-mcp) (★9) | MCP | ⚠️ GPL-3.0 | 대화 | 이력서 초안 | 대화형 초안 | 정체(2025-05) |
| [aarangop/resume-mcp](https://github.com/aarangop/resume-mcp) (★2) | MCP | ✅ MIT | — | — | 구직 보조 MCP | 소규모 |

## 4. SaaS (글로벌)

| 서비스 | 입력 | 출력 | 눈에 띄는 기능 | 약점 / 참고 |
|---|---|---|---|---|
| [Teal](https://www.tealhq.com/tools/resume-builder) | 기존 이력서 업로드, LinkedIn import | 다중 버전 이력서 | 버전마다 드래그로 경험을 골라 넣음, JD 대비 "15+가지" 분석과 ATS 점수 | 점수 근거가 불투명함 |
| [Rezi](https://www.rezi.ai/tools/ai-resume-agent) | 기존 Rezi 이력서, JD | 이력서 | AI Agent가 **원본이 아닌 사본**에서 작업. [AI Keyword Targeting](https://rezi.ai/rezi-docs/ai-keyword-targeting-explained)으로 빠진 키워드를 보여주고 삽입을 도움 | 키워드 삽입이 과장으로 이어질 위험 |
| [Kickresume](https://www.kickresume.com/en/ai-resume-writer/) | 직무명 등 최소 입력 | 템플릿 이력서 | 몇 초 만에 "AI가 전부 작성" | 근거 없는 생성. 우리가 피해야 할 패턴 |
| [Enhancv](https://enhancv.com/features/) | 이력서, JD | 이력서, 면접 준비 | 27개 항목 체크, **Enhancv Resume MCP**(Claude/ChatGPT에서 사본을 테일러링) | ATS 점수 중심 마케팅 |
| [Huntr](https://huntr.co/) | Chrome 클리퍼로 공고 저장 | 트래커, 맞춤 이력서·커버레터 | 공고 보관(내려가기 전에 저장), 지원 CRM, 지도 보기 | 이력서는 부가 기능 |
| [Jobscan](https://www.jobscan.co/resume-scanner) | 이력서 + JD | Match Rate 리포트 | 100점 Match Rate, 5개 카테고리별 이슈, 회사 URL로 ATS 종류 감지 | "ATS 점수 장사"의 대표 사례 |
| [gitconnected](https://gitconnected.com/resume-builder) | GitHub | PDF·JSON Resume·웹 | GitHub와 동기화해 자동 갱신 | 위 2절 참고 |

## 5. SaaS (한국)

| 서비스 | 확인한 기능 | 우리에게 주는 시사점 |
|---|---|---|
| 원티드 — [이력서 코칭 에이전트](https://help.wanted.co.kr/hc/ko/articles/52503274653337--%EA%B0%9C%EC%9D%B8-%EC%9D%B4%EB%A0%A5%EC%84%9C-%EC%BD%94%EC%B9%AD-%EC%97%90%EC%9D%B4%EC%A0%84%ED%8A%B8-%EA%B8%B0%EB%8A%A5-%EC%B6%94%EA%B0%80), [블로그](https://blog.wantedlab.com/library/service/ai-agent-resume), [원티드 이력서](https://www.wanted.co.kr/cv/intro) | 포지션을 고르면 **최대 8개 항목** 수정 제안 → "적용하기" 후 편집. 합격 데이터로 AI가 재구성한 **가상 샘플 이력서** 제공(실제 개인 이력서 아님 명시). 하루 3회 제한. 기존 파일을 원티드 포맷으로 변환 | 제안은 "적용 버튼이 있는 diff" 형태가 좋음. 제안 개수를 제한해 집중시킴 |
| 잡코리아 — [AI 이력서 에이전트](https://aitimes.kr/news/articleView.html?idxno=42944) (2026-11 출시) | 등록 이력서·PDF·워드·이미지·링크 → 잡코리아 양식 자동 구성. 경력기술서·프로젝트·수상·자소서를 항목별로 진단하고 **수정 이유 제시**, 전체/부분 재작성. "기존 이력서와 요청 범위 안에서만 수정"하는 허위 생성 방지 장치 | 수정 이유를 함께 보여주고, 수정 범위를 원본 안으로 제한하는 것은 업계 표준이 되는 중 |
| 사람인 — [AI 자소서 코칭 개편](https://zdnet.co.kr/view?no=20260903084122), [AI 서류합격 코칭](https://saramin.co.kr/zf_user/member/ai-cover-letter) | AI 진단·첨삭, 전후 비교, 경쟁자 대비 강약점, 직무 적합도, 타깃 공고 맞춤 이력서 보완 | 전후 비교(diff) UI. "경쟁자 대비"는 근거가 불투명함 |
| 점핏(사람인 개발자 플랫폼) — [이력서 개편 기사](https://www.saramin.co.kr/zf_user/help/live/view?idx=108972&listType=news) | 프로젝트·기술스택 중심 커스텀 항목, **다중 이력서**(예: Java용/C용, PM용 이력서 분리), 직무·연차별 샘플 | 기술스택·직무별 변형본을 만드는 것은 한국 개발자의 실제 니즈 |
| 리멤버 — [건강보험공단에서 경력 불러오기](https://support.rememberapp.co.kr/hc/ko/articles/34814266756505-%EA%B1%B4%EA%B0%95%EB%B3%B4%ED%97%98%EA%B3%B5%EB%8B%A8%EC%97%90%EC%84%9C-%EA%B2%BD%EB%A0%A5-%EB%B6%88%EB%9F%AC%EC%98%A4%EA%B8%B0) | 본인인증으로 회사명·입퇴사일 자동 기입, 총 경력 연수 자동 계산, 재직 회사 임직원에게 프로필 자동 차단, 업무 상세 50자 이상 작성 유도 | **검증된 뼈대(회사·기간)는 공식 소스에서, 서술은 활동 로그에서** 가져오는 구조가 이상적임. 재직사 차단 같은 프라이버시 기본값 |
| 프로그래머스 — [이력서 클리닉(백엔드 경력)](https://community.programmers.co.kr/post/11650) | 면접관 관점 조언: 공고에 답이 있음, 공백기 대응, GitHub 포트폴리오와 배포 경험이 더 강함, 솔직하게 쓰기 | 이번 조사에서 프로그래머스의 현행 AI 이력서 *기능*은 확인하지 못함. 콘텐츠만 참고 |

---

## 6. 한국 개발자 이력서 관행 (요약)

- **문서가 셋으로 나뉜다.** 이력서는 "어디서·언제·무슨 직무". 경력기술서는 "그 자리에서 무엇을 바꿨나". 포트폴리오는 "직접 보여줄 수 있나"(코드·화면·배포 링크). ([IT에듀](https://itedu.kr/developer-career-description-guide/)) 경력기술서는 경력직 지원의 본문이고 이력서와 다른 문서로 따로 만든다. ([cicerone](https://github.com/svy04/cicerone))
- **프로젝트 단위로 쓴다.** 회사 단위로 "API 개발 및 유지보수"라고 쓰면 1년 차와 5년 차가 똑같아 보인다. 프로젝트 하나는 **기간·소속 → 역할(팀 규모와 내 범위) → 이 프로젝트에서 직접 쓴 기술 → 문제 → 행동 → 결과** 순서로 쓴다. STAR를 경력기술서 형식으로 펼친 것이다. ([IT에듀](https://itedu.kr/developer-career-description-guide/))
- **수치화는 측정 근거와 함께 쓴다.** "성능 50% 개선"을 쓰면 "어떻게 측정했나"를 반드시 묻는다. 기준·도구·비교 시점을 붙이고, 기억나지 않으면 지어내지 말고 "바뀐 상태"로 쓴다. 팀 성과(MAU 증가)와 내 기여는 분리한다. ([IT에듀](https://itedu.kr/developer-career-description-guide/))
- **한 줄 공식은 "A 업무를 B 방법으로 수행했고 그 결과 C를 이뤘다".** 분량은 1~2페이지. ([awesome-korean-resume](https://github.com/9j/awesome-korean-resume))
- **빼는 것**: 사진·주소·장황한 자소설·잡포털식 표. **넣는 것**: 기술 역량 요약과 경험 요약. 노션·웹·GitHub·PDF 등 형식은 다양하다. ([Awesome_Resume_Portfolio](https://github.com/codingmonster-tv/Awesome_Resume_Portfolio))
- **당연한 내용은 빼고 "무엇을 더 잘하는 사람인지"를 쓴다.** CRUD, 협업, 모니터링 같은 기본기 나열과 기술스택 중복을 피하고, 목적·의사결정·임팩트를 쓴다. ([황준일](https://junilhwang.github.io/TIL/career/how-to-write-a-resume))
- **신입과 경력의 구분**: 보수를 받은 일만 "경력"이고 국비 과정·동아리는 "경험"이다(NCS 기준). ([IT에듀](https://itedu.kr/developer-career-description-guide/)) 경력직은 현 직책·기술스택·오픈소스·강연·블로깅을 본다. ([awesome-korean-resume](https://github.com/9j/awesome-korean-resume))
- **기술스택·직무별로 여러 버전**을 둔다. ([점핏](https://www.saramin.co.kr/zf_user/help/live/view?idx=108972&listType=news))

---

## 7. 우리가 가져올 기능 Top 10

| # | 기능 | 근거 도구 | 난이도 | 메모 |
|---|---|---|---|---|
| 1 | **근거 은행(evidence bank)**: 모든 문장에 출처 ID(커밋 SHA·PR URL·Notion 페이지)를 붙이고, 근거 없는 문장은 생성하지 않음 | reactive-resume/skills `accomplishment-inventory`, Resume-Matcher "마스터에 없는 것 추가 금지", 잡코리아 "범위 내 수정" | 중 | 우리 차별점의 핵심. 출력 옆에 근거 링크를 달아 면접 대비 자료로도 씀 |
| 2 | **다중 소스 활동 수집기**: 로컬 git(여러 repo, author·기간 필터) + GitHub(merged PR·이슈·**PR 리뷰**) + Notion | git-standup, bragbot, reflect | 중 | 원문은 로컬에서만 처리. MIT 코드 일부 재사용 가능 |
| 3 | **커밋 → 프로젝트 클러스터링 → 한국식 경력기술서 6칸**(기간·역할·기술·문제·행동·결과) 초안 | IT에듀 관행, cicerone, latex_resume_template_kor | 상 | 가장 어려우면서 가장 큰 가치. diff 통계로 "직접 쓴 기술" 추출 |
| 4 | **빈칸 인터뷰 루프**: 수치·팀 규모·문제 배경이 비면 지어내지 않고 되묻기. 기억이 안 나면 "바뀐 상태"로 쓰거나 "약 N"으로 표기 | michael-marcal/brag(초안 → 리뷰어 → 되묻기), reactive-resume/skills `resume-bullet-writer` | 하~중 | skill 프롬프트만으로 구현 가능 |
| 5 | **마스터 데이터 하나 + JD별 파생본**(raw는 복사만 하고 삭제 금지, 무엇을 골랐는지 먼저 보여줌) | vibe-resume-skill(아이디어만), claude-code-job-tailor(아이디어만), Resume-Matcher, 점핏 다중 이력서 | 중 | NC 라이선스 도구는 코드·프롬프트를 쓰지 않고 개념만 참고 |
| 6 | **표준 스키마 + 결정적 렌더러**: JSON Resume 호환 + "projects" 확장, YAML/JSON → Markdown·DOCX·PDF(Typst) | JSON Resume, RenderCV, YAMLResume, cv-claw | 중 | 모두 MIT라서 직접 의존해도 됨. 스키마 검증으로 날짜 오류 잡기 |
| 7 | **수정 제안은 diff + 이유 + 적용 버튼**, 한 번에 최대 N개 | 원티드(최대 8개), 잡코리아(수정 이유), 사람인(전후 비교), Rezi(사본에서 작업) | 하 | 원본은 절대 덮어쓰지 않음 |
| 8 | **JD 매칭은 설명 가능한 순수 코드로**: "이미 가진 키워드 / 근거는 있는데 이력서에 없는 것 / 정말 없는 것" 3분류 | Resume-Matcher(LLM 없는 점수 공식), claude-code-job-tailor(요구사항 가중 순위) | 중 | 점수 하나보다 3분류 목록이 핵심. 갭은 "채울 것"이 아니라 "솔직히 없음"으로 표시 |
| 9 | **로컬 우선 + 업로드 전 마스킹**: 사내 repo·Notion 원문은 로컬에서만 처리, 회사 기밀·고객명·제3자 이름을 마스킹한 뒤 요약만 내보냄. Ollama 옵션 | IT-Resume-MCP, OpenResume, JadeAI, 리멤버 재직사 차단 | 중 | 회사 기밀·개인정보 리스크 대응 |
| 10 | **상시 brag 로그**: 주 1회(또는 cron/daemon) 자동 수집 → 짧은 성과 메모 누적 → 이직 시점에 바로 경력기술서로 | bragbot daemon, bovem/brag, reflect | 하 | Hermes cron과 궁합이 좋음. "이직할 때 기억 안 남" 문제 해결 |

선택 기능(Top 10 밖): 포트폴리오 정적 사이트 생성(gitfolio·resume-nextjs 참고, Astro), 지원 현황 트래커(Huntr·Reactive Resume), PDF 역추출 파싱 검사(Resume-Matcher의 pdfminer 방식). glue work(리뷰·멘토링·문서) 섹션은 reflect의 경고를 반영해 #2·#4에 포함한다.

## 8. 하지 말 것

1. **없는 경험·수치를 지어내지 않는다.** Kickresume식 "AI가 전부 작성"은 하지 않는다. 근거 ID가 없으면 문장을 만들지 않는다. 수치는 측정 근거가 있을 때만 쓰고 추정치는 "약"으로 표기한다.
2. **팀 성과를 내 성과처럼 쓰지 않는다.** 커밋 author와 PR 기여 비율로 "내 범위"를 분리한다.
3. **ATS 점수 장사를 하지 않는다.** Jobscan·Teal식 100점 점수를 주 지표로 쓰지 않는다. 쓰더라도 공식을 공개하고(Resume-Matcher처럼) 3분류 갭 리스트를 주 지표로 둔다.
4. **JD 키워드를 근거 없이 끼워 넣지 않는다.** 키워드 스터핑과 흰 글씨 숨김 같은 꼼수를 금지한다.
5. **원본을 덮어쓰지 않는다.** 마스터 데이터는 불변이고 파생본은 사본이다.
6. **사내 원문을 외부 LLM이나 서버로 보내지 않는다.** 기본은 로컬, 외부 전송은 마스킹된 요약만, 사용자 확인 후에만 한다.
7. **"합격 확률"·"경쟁자 대비" 같은 근거 없는 예측치를 내지 않는다.** 채용 결과 데이터 없이는 유사도일 뿐이다.
8. **NC·GPL·AGPL·무라이선스 코드와 프롬프트를 복사하지 않는다.** 특히 claude-code-job-tailor와 vibe-resume-skill(CC BY-NC), OpenResume·resume-lm·react-ultimate-resume(AGPL), gitfolio·cicerone(GPL), awesome-claude-skills·michael-marcal/brag·GitHub Résumé(무라이선스). 의존해도 되는 것은 JSON Resume·RenderCV·YAMLResume·Reactive Resume·reactive-resume/skills·cv-claw·git-standup·bragbot·reflect·IT-Resume-MCP·jobstack(MIT)과 Resume-Matcher·JadeAI(Apache-2.0)이다.
9. **AI가 템플릿과 레이아웃을 매번 새로 만들게 하지 않는다.** 결정적 템플릿으로 렌더한다(vibe-resume-skill·cv-claw가 지적한 "스타일 표류" 문제).
10. **커밋 수·잔디 같은 허영 지표를 성과로 포장하지 않는다.** 활동량 통계는 부록으로만 두고 본문은 문제-행동-결과로 쓴다.

---

### 조사 한계
- GitHub 검색 API가 도중에 rate limit에 걸려서 일부 키워드 검색("resume from git commits" 등)은 끝까지 돌리지 못했다. 개별 저장소 메타데이터는 모두 확인했다.
- Teal·Kickresume·Enhancv·Rezi의 가격과 정확한 무료 범위는 확인하지 않았다.
- 프로그래머스의 현행 이력서 기능 페이지는 찾지 못해서 커뮤니티 글만 인용했다. 리멤버는 경력 불러오기 기능만 확인했다.
- anthropics/skills는 repo 단위 SPDX가 null이다. 개별 스킬을 재사용하려면 해당 폴더의 LICENSE를 다시 확인해야 한다.
