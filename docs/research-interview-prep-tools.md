# 면접 질문 생성 · 면접 대비 공부자료 도구 비교 조사

- 작성일: 2026-12-13 (KST)
- 목적: 사용자의 **실제 프로젝트·커밋·이력서**로 (a) 예상 면접 질문(프로젝트 꼬리질문/기술 심화/시스템 설계/인성·컬처핏), (b) 공부자료(개념 노트, 답변 뼈대, 참고 링크, 플래시카드)를 만드는 **로컬 우선 agent skill + 스크립트** 설계 근거 마련
- 조사 방법: `gh api`(별 수·라이선스 SPDX·README 직접 확인), `web_search` + `web_extract`(SaaS 공식 페이지). 아래 링크는 모두 이번 조사에서 실제로 열어 보거나 GitHub API로 존재를 확인한 것만 적었다.
- 라이선스 표기 규칙
  - ✅ 재사용 가능: MIT / Apache-2.0 / WTFPL / CC BY 4.0 (출처 표기 조건)
  - ⚠️ 조건부: CC BY-SA(동일조건 — 파생 콘텐츠도 CC BY-SA여야 함), GPL(코드 파생물에 GPL 전파)
  - ⛔ 재사용 불가: **무라이선스(NONE)** = 저작권 전부 보유, **CC BY-NC(-SA)** = 비영리 한정 → 상용/배포 가능성 있는 우리 도구에 본문 복제 금지. 아이디어·구조 참고만.
  - SaaS는 전부 독점 — 기능 아이디어 참고만.
- 별 수는 2026-12-13 기준 GitHub API 값.

---

## 1. 오픈소스: 질문 은행 · 학습 자료 저장소

| # | 도구 | 형태 | 라이선스 (재사용) | 입력 | 출력 | 좋은 점 | 약점 |
|---|---|---|---|---|---|---|---|
| 1 | [gyoogle/tech-interview-for-developer](https://github.com/gyoogle/tech-interview-for-developer) (★17.7k) | 한국어 CS 면접 마크다운 백과 | MIT ✅ (LICENSE 파일, 출처·저작권 고지 유지) | 없음(정적) | 주제별 개념 문서(자료구조/OS/네트워크/DB/언어 등) | 한국어, 신입 CS 범위 넓음, 기여자 58명 | 프로젝트 맞춤 없음, 일부 문서 오래됨(마지막 push 2025-06), 출처 표기 문서별로 고르지 않음 |
| 2 | [JaeYeopHan/Interview_Question_for_Beginner](https://github.com/JaeYeopHan/Interview_Question_for_Beginner) (현 jbee37142, ★21.9k) | 한국어 기술면접 가이드 | MIT ✅ | 없음 | Q&A형 개념 정리 | 짧고 질문 중심, 한국 면접 관용 질문 잘 반영 | 2024-08 이후 갱신 정체, 심화 꼬리질문 부족 |
| 3 | [donnemartin/system-design-primer](https://github.com/donnemartin/system-design-primer) (★380k) | 시스템 설계 학습서 + **Anki 덱** | README에 **CC BY 4.0** 명시 ✅ (GitHub SPDX는 NOASSERTION으로 표시되나 README License 절에 CC BY 4.0) | 없음 | 설계 개념, 예제 설계 문제와 풀이, Anki 플래시카드 덱 | 설계 질문의 사실상 표준 레퍼런스, 간격반복 덱까지 제공 | 대규모 서비스 일반론 → 사용자 프로젝트 규모와 괴리, 한국어 번역본 품질 편차 |
| 4 | [jwasham/coding-interview-university](https://github.com/jwasham/coding-interview-university) (★366k) | CS 학습 커리큘럼(링크 모음) | CC BY-SA 4.0 ⚠️ (가져다 쓴 문서는 동일 라이선스 유지 필요) | 없음 | 체크리스트형 학습 계획 + 영상/글 링크 | 학습 로드맵 구조(체크박스) 좋음 | 코딩테스트·이론 위주, 프로젝트 면접 무관, 분량 과다 |
| 5 | [arialdomartini/Back-End-Developer-Interview-Questions](https://github.com/arialdomartini/Back-End-Developer-Interview-Questions) (★17k) | 백엔드 질문 목록(답 없음) | GPL-2.0 ⚠️ (질문 텍스트 재배포 시 GPL 조건) | 없음 | 설계·패턴·분산·보안 등 개방형 질문 | "정답 없는 토론형" 질문 → 트레이드오프 질문 템플릿 원천으로 좋음 | 답·근거 없음, 영문 |
| 6 | [yangshun/tech-interview-handbook](https://github.com/yangshun/tech-interview-handbook) (★144k) | 영문 면접 핸드북 | MIT ✅ | 없음 | 코딩 패턴, 행동면접 질문, 이력서 팁 | 행동 질문 목록·답변 구조 정리가 실용적 | 미국 빅테크 기준, 한국 컬처핏과 차이 |
| 7 | [kdn251/interviews](https://github.com/kdn251/interviews) (★65.6k) | 알고리즘·자료구조 모음 | MIT ✅ | 없음 | 개념+문제 링크 | 자료구조 요약 간결 | 코딩테스트 한정 |
| 8 | [Olshansk/interview](https://github.com/Olshansk/interview) (★18.4k) | 면접 준비 링크 모음 | WTFPL ✅ | 없음 | 링크/요약 | 제약 없는 라이선스 | 큐레이션 오래됨 |
| 9 | [DopplerHQ/awesome-interview-questions](https://github.com/DopplerHQ/awesome-interview-questions) (★86k) | 질문 리스트들의 리스트 | **NONE ⛔** | 없음 | 언어/기술별 질문 저장소 링크 | 기술별 질문 소스 찾기용 색인 | 무라이선스 → 목록 복제 불가, 링크만 참조 |
| 10 | [WeareSoft/tech-interview](https://github.com/WeareSoft/tech-interview) (★4.9k) | 한국어 기술면접 정리 | **NONE ⛔** | 없음 | 주제별 질문+정리 | 한국 면접 빈출 주제 체크용 | 무라이선스, 2022 이후 정체 |
| 11 | [ksundong/backend-interview-question](https://github.com/ksundong/backend-interview-question) (★6k) | 한국어 백엔드 면접 질문 | **CC BY-NC-SA ⛔** (README에 "CC BY-NC-SA", 하단 배지는 CC BY-NC 2.0 KR) | 없음 | 질문+짧은 답 | 실제 받은 질문 위주라 현실적 | 비영리 한정 → 우리 도구에 번들 금지 |

**시사점**: 한국어로 번들 가능한 질문 은행은 사실상 gyoogle(MIT)·JaeYeopHan(MIT) 두 개, 설계는 system-design-primer(CC BY 4.0). 그 외는 "주제 체크리스트 참고"까지만.

---

## 2. 오픈소스: AI 모의면접 · 질문 생성 프로젝트

| # | 도구 | 형태 | 라이선스 | 입력 | 출력 | 좋은 점 | 약점 |
|---|---|---|---|---|---|---|---|
| 1 | [ivanzwb/openjob](https://github.com/ivanzwb/openjob) (★8) | 데스크톱+모바일 "备考 Agent" | Apache-2.0 ✅ | JD, 이력서, 면접 날짜, 일일 가용 시간, 코드 저장소 | 고려 포인트 트리, 일일 학습 계획, 해설, "考我"(퀴즈), 모의면접, 숙련도 | **JD×이력서로 4분류(必深挖/短板/雷区/加分项)**, 면접일 역산 일정, 숙련도→다음 계획 피드백 루프, 소스 분석 결과에 `file:line` 근거 표기 | 중국어, 초기 프로젝트, 무거움(Electron+모바일) |
| 2 | [girik-chadha/interviewer-mcp](https://github.com/girik-chadha/interviewer-mcp) (★1) | MCP 서버(Claude용) | MIT ✅ | GitHub repo, JD·회사·CV | 코드맵, 섹션별 소크라테스식 학습, 모의면접, 약점 기록 | **내 repo 코드를 섹션 단위로 인덱싱→"이 함수 설명해 봐"**, 세션 간 약점 점수 저장, 8개 툴(`ingest_repo`, `get_interview_targets`, `log_interview_result`, `get_progress` 등) 설계가 우리 목표와 거의 동일 | 별 1개, 성숙도 미검증, GitHub 의존 |
| 3 | [jennifer88huang/interview-skills](https://github.com/jennifer88huang/interview-skills) (★420) | Agent Skill(SKILL.md) + 웹 UI | **NONE ⛔** (README에 LICENSE 배지 있으나 저장소에 LICENSE 파일 없음, API도 NONE) | JD + 이력서, 회사, 라운드 | 맞춤 질문, JD-이력서 매칭도, 이력서 약점, 꼬리질문, HR·연봉협상 모의 | BEI/STAR 행동면접 프레임, 회사 프로필, 다회차 면접 흐름 | 중국어 중심, 무라이선스(프롬프트 복제 불가) |
| 4 | [ngoanpv/DeepInterview](https://github.com/ngoanpv/DeepInterview) (★83) | 음성 우선 멀티에이전트 모의면접(self-host) | Apache-2.0 ✅ | CV + JD | 적응형 질문 계획, 음성 면접, 채점, 약점 학습 코치 | **prep(무거운 추론)→live(가벼운 실시간)→post(채점·코치) 3단 파이프라인**, mock 어댑터로 키 없이 테스트 | 본인도 "early open build"라 명시, 음성/리서치는 유료 키 필요 |
| 5 | [IliaLarchenko/Interviewer](https://github.com/IliaLarchenko/Interviewer) (★127) | Gradio 앱, HF Space | Apache-2.0 ✅ | 면접 유형(코딩/시스템설계/ML) | 음성 대화 면접 + 피드백 | 로컬 모델·OpenAI 교체 가능, STT/TTS 스트리밍 | 이력서 맞춤 없음, 일반 문제 위주 |
| 6 | [LingyiChen-AI/JadeAI](https://github.com/LingyiChen-AI/JadeAI) (★2k) | 로컬 우선 이력서 빌더 + 모의면접(데스크톱/Docker) | Apache-2.0 ✅ | 이력서 | 이력서 템플릿, AI 최적화, 면접 리포트 | "데이터는 로컬, 계정 없음" 로컬 우선 배포 모델 | 면접 기능은 부가 기능, 질문 깊이 미확인 |
| 7 | [Tameyer41/liftoff](https://github.com/Tameyer41/liftoff) (★1.5k) | Next.js 모의면접 템플릿 | MIT ✅ | 녹화 답변 | Whisper 전사 + GPT 피드백 | 단순·배포 쉬운 구조 | 고정 질문, 이력서 미반영 |
| 8 | [KoSeonJe/rehearse](https://github.com/KoSeonJe/rehearse) (★0) | 한국 개발자 모의면접 웹 | **NONE ⛔** | 이력서 PDF, 직무·연차·주제 | 맞춤 CS/설계/행동 질문, 최대 3라운드 후속질문(**심화·보충·반론**), 타임스탬프 피드백, 모범답안, 복습 목록 | 후속질문 3유형 분류가 명확, "복습 목록에 담기" | 무라이선스, 클라우드 무거움 |
| 9 | [d102-preview/preview](https://github.com/d102-preview/preview) (★16) | SSAFY 우수 프로젝트 | **NONE ⛔** | 이력서 | 이력서 기반 질문, 연습/실전 모드, 무작위 꼬리질문, 분석 보고서 | 연습(키워드·스크립트 보기) vs 실전 모드 분리 | 영상·감정분석 중심, 무라이선스 |
| 10 | [interview-partner/interview-partner](https://github.com/interview-partner/interview-partner) (★0) | 이력서 기반 AI 면접+화상 모의면접 | Apache-2.0 ✅ | 이력서 | 질문 생성, 답변 분석→꼬리질문 | 한국어, 재사용 가능 라이선스 | 활동 거의 없음 |
| 11 | [with-developer/Interview-Question-Generator](https://github.com/with-developer/Interview-Question-Generator) ("당면행", ★3) | Flask 웹(서비스 종료) | MIT ✅ | 직무, 자소서 항목·내용, 프로젝트 | 면접 질문 + **질문 의도** | 질문마다 "의도"를 붙이는 출력 형식 | 종료, GPT-3.5 단발 생성 |
| 12 | [jxmen-workspace/cs-ai-interviewer](https://github.com/jxmen-workspace/cs-ai-interviewer) (★5) | Spring AI(Claude) CS 면접 | NONE ⛔ | CS 주제 선택 | AI가 CS 질문·채점 | 한국어, Claude 사용 | 이력서 미반영 |
| 13 | [FRONT-END-BOOTCAMP-PLUS-5/Fiterview](https://github.com/FRONT-END-BOOTCAMP-PLUS-5/Fiterview) (★4) | 이력서+공고 기반 3D 아바타 면접 | NONE ⛔ | 이력서, 채용공고 | 맞춤 질문, 음성분석, 피드백 리포트 | 강/약점 수치화 목표 | 무라이선스, 데모 계정 공개 |
| 14 | [GoNextPath/interview-prep-agents](https://github.com/GoNextPath/interview-prep-agents) (★8) | 4-에이전트 파이프라인 스캐폴드 | MIT ✅ | 주제·난이도 | 질문→루브릭 채점→피드백→메트릭 | 생성/평가/피드백/지표 분리 구조 | 전부 stub(미구현) |

---

## 3. Claude Skill / MCP / GPTs 형태

| # | 도구 | 형태 | 라이선스 | 입력 | 출력 | 좋은 점 | 약점 |
|---|---|---|---|---|---|---|---|
| 1 | [techeer-sv/Career-Skills](https://github.com/techeer-sv/Career-Skills) (★130) | 한국어 Claude Code/Codex 스킬 묶음 | MIT ✅ | 공고, 이력서, GitHub, 포폴 | `hiring-prep-interview`(공고 분석+병렬 리서치 예상질문), `hiring-sim-interview`(기술/인성/컬처핏), **`hiring-sim-resume-redteam`(수치 현실성·GitHub 코드 대조로 감점 적발)** | 한국 채용 맥락, "레드팀" 관점, 파이프라인 REJECT 시 중단 | 공부자료/플래시카드 없음, 간격반복 없음 |
| 2 | [empathetech/mock-interview](https://github.com/empathetech/mock-interview) | Claude Code skill + 로컬 UI | **NONE ⛔** | 역할·라운드 | 터미널 면접관, 코드 에디터/설계 캔버스/SQL 콘솔, Plus/Minus/Delta 회고, 로컬 포트폴리오 저장 | 추가 API 비용 없이 구독 내 실행, 세션 로컬 누적 | 무라이선스, 이력서·repo 기반 질문은 약함 |
| 3 | [aiskilloftheweek/.../mock-interview-simulator SKILL.md](https://raw.githubusercontent.com/aiskilloftheweek/claude-ai-skill-of-the-week/main/skills/014-mock-interview-simulator/SKILL.md) (repo ★176) | 단일 SKILL.md | **NONE ⛔** | 역할·회사, 유형, 연차, 이력서 3–5줄, 약점, 세션 목표 | 풀 모의면접 / Drill 모드 | **Phase 0 Intake를 한 메시지 폼으로**, 트리거 문구·비적용 범위 명확 | 범용(개발자 특화 아님), 무라이선스 |
| 4 | [abhishek2409/interview-claude-skills](https://github.com/abhishek2409/interview-claude-skills) | Claude skill + 라운드별 시스템 프롬프트 | MIT ✅ | 회사, 직급, 이력서, 라운드, 난이도 | 빅테크 스타일 하루 면접 시뮬 | 라운드별 프롬프트 분리 | 별 0, 미국 빅테크 편향 |
| 5 | [HelloGGX/interview-mcp-server](https://github.com/HelloGGX/interview-mcp-server) (★11) | MCP(면접관용) | NONE ⛔ | 이력서, 녹음 | 질문·답안 추출, 종합평가 | 이력서→질문 자동화 IDE 연동 | 면접관 측 도구, 무라이선스 |
| 6 | [levidius/GPTs — InterviewCoach](https://github.com/levidius/GPTs/blob/main/gpts/InterviewCoach.md) (공개된 GPT 시스템 프롬프트) | Custom GPT | 프롬프트 출처 불명확 ⛔ | 이력서, JD, 유형, 면접관 역할, 문항 수(≤10), 모드 | Practice 모드(문항별 즉시 피드백) / Mock 모드(끝에 총평) | **연습/실전 모드 2분법**, 한 번에 한 질문 | STAR 일반론, 기술 깊이 없음 |
| 7 | (참고) [girik-chadha/interviewer-mcp](https://github.com/girik-chadha/interviewer-mcp) | MCP | MIT ✅ | 위 2-2 참조 | | repo 기반 질문의 가장 직접적 선례 | |

---

## 4. SaaS (해외)

| # | 도구 | 형태 | 라이선스 | 입력 | 출력 | 좋은 점 | 약점 |
|---|---|---|---|---|---|---|---|
| 1 | [Final Round AI](https://finalroundai.com/ai-mock-interview) | 데스크톱 앱 "Interview CoPilot" | 독점 | Goal(지원 건), 이력서, 자료 | 8종 연습(General/Coding/System Design/Behavioral/Product Case/Data·ML/연봉협상/리크루터 스크린) + debrief로 약한 순간 재연습 | 지원 건(Goal) 단위로 이력서·자료 묶음 | 핵심 상품이 **실시간 면접 중 답변 보조(Live/Stealth)** → 부정행위 리스크, 우리가 따라 하면 안 됨 |
| 2 | [interviewing.io](https://interviewing.io/) | 익명 사람 모의면접 + AI Interviewer | 독점 | 일정·분야 | FAANG 엔지니어와 익명 면접·피드백, AI 면접관(코딩·설계), Beyond CtCI 문제 200+ 무료 | 실제 면접관 품질, 익명성 | 사람 세션은 회당 $179부터(제3자 리뷰가 FAQ 인용 — [prachub](https://prachub.com/resources/interviewing-io-pricing) 검색 스니펫 기준), 이력서 맞춤 약함 |
| 3 | [Pramp](https://www.pramp.com/) → [Aced(구 Exponent) Practice](https://www.aced.io/practice/ai-mock-interviews) | P2P 무료 모의면접 + AI 면접 | 독점 | 일정·주제 | 동료 매칭 + 문제 제공, AI 면접은 루브릭 기반 피드백·전사 | 서로 면접관이 되어 보는 경험, 루브릭 채점 | 2024-07부터 Pramp 세션은 Aced로 이전, 프로젝트 맞춤 없음 |
| 4 | [Yoodli](https://yoodli.ai/use-cases/interview-preparation) | AI 롤플레이 코칭 | 독점 | 시나리오/역할 | 동적 후속 질문, 구조·자신감·길이 피드백, Coach가 세션 누적 | 전달력(말하기) 코칭 강함 | 기술 내용 깊이 없음, 기업용 중심 |
| 5 | [Huru](https://huru.ai) | 웹/앱 AI 모의면접(무료) | 독점 | 242+ 직무 라이브러리, 붙여넣은 JD, 직접 쓴 질문 | 라이브 AI 면접관(후속질문), 답변별 relevance·structure·specificity·impact·articulation 점수 | 평가 축 5개가 명확, 직접 질문 입력 가능 | 범용 직무, 개발 심화 없음 |
| 6 | [Big Interview](https://biginterview.com/platform/practice-with-interview-simulator) | 면접 훈련 플랫폼(B2B 대학·기관) | 독점 | 이력서 또는 JD | 맞춤 질문, 음성 전용(폰 스크린) PracticeAI, 비디오 분석(시선·속도·군말), 단계별 **Answer Builder** | 답변 구조 빌더, 1000+ 질문 | 비언어 중심, 개발자 기술 깊이 약함 |

## 5. SaaS (한국)

| # | 도구 | 형태 | 라이선스 | 입력 | 출력 | 좋은 점 | 약점 |
|---|---|---|---|---|---|---|---|
| 1 | [사람인 AI 모의면접](https://www.saramin.co.kr/zf_user/member/ai-interview) ([응시방법](https://m.saramin.co.kr/help-word/view?idx=1063&keyword=%EC%B1%84%EC%9A%A9%EC%A0%95%EB%B3%B4&list_idx=15&page=1)) | 유료 이용권(30일), PC/모바일 | 독점 | 이력서, 사람인 공고 URL, 기업/전형 선택 | AI 휴먼 면접관(연차·성향 선택), 꼬리질문, 연습(가이드)/실전 모드, 리포트(강약점·예상질문·예시답안) | **연습면접 vs 실전면접 분리**, 공고 URL 맞춤, 답변 가이드에 "질문 의도·흐름 키워드" ([IT조선 체험기](https://it.chosun.com/news/articleView.html?idxno=2023092139868)) | 범직군, 개발 기술 심화 약함, 이력서·영상 비식별 후 통계 활용 조항 |
| 2 | 잡코리아 AI 서비스 ([사용 후기 블로그](https://ssong-ngu.com/entry/%EC%9E%A1%EC%BD%94%EB%A6%AC%EC%95%84-AI-%EC%84%9C%EB%B9%84%EC%8A%A4-%EC%A7%81%EC%A0%91-%EC%8D%A8%EB%B3%B4%EB%8B%88-%EC%96%B4%EB%95%A0%EC%9D%84%EA%B9%8C)) | AI 자소서 분석·영상 면접 연습 | 독점 | 자소서, 웹캠 답변 | 표정·시선·속도 분석, 자소서 점수 | AI역량검사 대비용 | 후기상 "답변 **내용** 피드백은 부족" — 비언어 위주 (공식 페이지 미확인, 2차 출처) |
| 3 | [뷰인터](https://viewinter.ai/) | AI 면접 연습(영상), 자소서 첨삭, 생기부 면접 | 독점 | 영상 답변, 자소서 | AI 영상 분석(누적 30만 건+ 표기) | 반복 연습 환경, 대중적 | 개발 직무 특화 아님 |
| 4 | [코멘토](https://comento.kr/index.php) | 현직자 Q&A 멘토링 + 5주 직무부트캠프 | 독점 | 질문 글 | 현직자 답변, 실무 과제 | 실제 현직자 관점 답변(면접 답변 방향 Q&A 다수) | AI 질문 생성 도구는 아님, 사람 의존 |
| 5 | [인프런 기술면접 태그](https://www.inflearn.com/tag-curation/skill/tech-interview) | 유료/무료 강의 | 독점 | — | "말이 트이는 CS 기술면접" 시리즈 등 강의·로드맵 | 말로 설명하는 연습 지향 강의 존재 | 정적 콘텐츠, 개인 맞춤 없음 |
| 6 | 꼬꼬면 / 모카번 / 테크톡 / 프리터뷰 / 잘봐요 ([잘봐요 팀 비교글](https://welldone-interview.co.kr/blog/developer-ai-tech-interview-tools-2026), 이해당사자 작성) | 개발자 기술면접 AI | 독점 | 이력서·포트폴리오·자소서·공고·연차/스택 | 꼬꼬면: 9분야 500+ CS 질문, **오답노트**, 우수답변 벤치마킹 / 모카번: 연차·스택 맞춤 + **기업 기술블로그 기반 질문** / 테크톡: 채팅 면접+오답노트 / 프리터뷰: 포트폴리오 읽는 3인 음성면접 / 잘봐요: BARS 리포트·AI 활용역량 평가 | 한국 개발자 시장 특화, 오답노트·기업 기술블로그 활용 | 개별 서비스 공식 페이지는 이번에 직접 확인 안 함(비교글 기준) |
| 7 | [프리터뷰 개발자 모의면접 가이드](https://preterview.com/guide/developer-mock-interview-guide) | 서비스 + 가이드 콘텐츠 | 독점 | 이력서·공고 | **4축(CS/프로젝트/행동/기술심층), 문장별 왜·대안·결과 3단 문답, 꼬리질문 체인 시트** | 방법론이 우리 설계와 가장 근접, "측정 안 했으면 안 했다고 말하라", AI가 말한 사실은 공식 문서로 확인 | 서비스 자체는 음성 모의면접(질문 목록 문서화 X) |
| 8 | [MockLive (makeinterview)](https://makeinterview.com/ko) | 라운드별 페르소나 모의면접 | 독점 | 공고+이력서 | 5페르소나(HR/매니저/기술전문가/부서장/임원), 단계(오프닝·이력서 드릴·역량·압박·역질문), 리포트가 **내 발화를 그대로 인용**, JD 문장별 질문 생성기(질문마다 출처 문장·평가 포인트·꼬리질문) | 근거 인용형 피드백 | 범직군 |

> 프로그래머스: 이번 조사에서 프로그래머스의 면접 질문/AI 모의면접 기능을 공식 페이지로 확인하지 못해 표에서 뺐다.

---

## 6. 우리가 가져올 기능 Top 10

| 순위 | 기능 | 근거(선례) | 난이도 |
|---|---|---|---|
| 1 | **증거 기반 질문 생성**: 이력서 문장·커밋·파일을 근거로 질문 생성, 질문마다 `source: resume L12 / commit abc123 / src/x.ts:40` 표기 | openjob `file:line` 근거, MockLive "질문마다 출처 문장", interviewer-mcp repo 인덱싱 | 중 (git log/diff 파싱 + 근거 청크 매핑) |
| 2 | **꼬리질문 사다리(5단)**: 소유권→동작 원리→결정(왜/대안)→장애→측정. 질문 1개당 2단 이상 꼬리 자동 생성 | [follow-up ladder](https://defend.anagat.net/methods/follow-up-ladder), [MockLive 꼬리질문 5유형](https://makeinterview.com/en/blog/mianshi-zhuishao-yuanxing), 프리터뷰 체인 시트, rehearse 심화·보충·반론 | 하 (프롬프트+템플릿) |
| 3 | **JD×이력서 4분류 우선순위**: 반드시 깊게 / 약점(공고엔 있고 이력서엔 없음) / 지뢰(썼는데 설명 못 할 것) / 가산점 | openjob 4분류 | 중 |
| 4 | **이력서 레드팀(수치 검증)**: "40% 개선" 같은 수치의 기준선·측정 조건·규모 현실성을 의심하는 질문 + 코드와 대조 | Career-Skills `resume-redteam`, 프리터뷰 "측정 조건 함께" | 중 |
| 5 | **질문별 공부노트 자동 생성**: 개념 3문장(정의·비교·적용), 내 프로젝트 연결, 답변 뼈대(불릿, 문장 X), 공식 문서 링크 | 프리터뷰 3문장 틀, 사람인 답변 가이드(의도·흐름 키워드) | 중 (링크는 공식 문서 화이트리스트 필요) |
| 6 | **플래시카드 내보내기(Anki TSV + guid)**, 재생성해도 중복 안 되는 안정 ID | system-design-primer Anki 덱, [Anki 헤더 지시자](https://dev.to/glenkit/anki-text-import-the-header-block-that-keeps-fields-from-breaking-39p8), genanki(MIT) | 하 |
| 7 | **약점 로그 + 간격 반복**: 답 못 한 질문/카드에 점수 기록, 다음 세션은 약점부터 | interviewer-mcp `log_interview_result`/`get_progress`, 꼬꼬면·테크톡 오답노트, rehearse 복습 목록, [FSRS](https://spacedrepetition.info/algorithms/fsrs) | 중 (FSRS는 py-fsrs MIT 사용 가능) |
| 8 | **연습 모드 / 실전 모드 분리**: 연습=문항마다 즉시 피드백+뼈대 열람, 실전=끝까지 묻고 마지막에 총평 | 사람인 연습/실전, InterviewCoach GPT Practice/Mock, preview 연습/실전 | 하 |
| 9 | **면접일 역산 학습 계획**: 남은 일수·하루 시간으로 질문/노트/카드 배분 | openjob 일일 계획, coding-interview-university 체크리스트 | 중 |
| 10 | **Intake 폼 + 라운드/페르소나**: 한 메시지로 직무·연차·회사·라운드(기술/설계/인성·컬처핏/임원) 받기, 라운드별 질문 성격 다르게 | aiskilloftheweek Phase 0, MockLive 5페르소나, abhishek2409 라운드별 프롬프트 | 하 |

보류(후순위): 음성/영상 비언어 분석(Big Interview·뷰인터·rehearse) — 로컬 우선·개발자 기술 깊이라는 우리 핵심과 거리가 멀고 비용이 큼.

---

## 7. 이력서 기반 꼬리질문 생성의 좋은 패턴

이력서 문장 하나(예: "Redis 캐시 도입으로 상품 목록 API p95 응답 800ms→120ms")에 대해 아래 유형별로 최소 1개씩, 각 질문에 2단 꼬리를 붙인다.

| 유형 | 질문 템플릿 | 확인하는 것 | 근거 데이터 |
|---|---|---|---|
| 1. 소유권 | "이 중 직접 짠 부분과 팀/튜토리얼에서 온 부분은?" | 기여 범위 | `git log --author`, 커밋 비율 |
| 2. 동작 원리 | "요청 하나가 들어오면 어떤 순서로 처리되나요? 실제 TTL/키 설계는?" | 구현 이해 | 해당 파일·설정값 |
| 3. 왜 그 기술? | "로컬 캐시·CDN·DB 인덱스 대신 Redis를 고른 이유? 검토한 대안 2개는?" | 대안 비교 여부 | package.json/의존성, ADR, PR 설명 |
| 4. 트레이드오프 | "그 선택으로 무엇을 포기했나요? (일관성, 운영 비용, 메모리)" | 비용 인식 | — |
| 5. 수치 검증 | "800ms는 어떤 환경·부하·기간에서 쟀나요? 기준선은? p95인가요 평균인가요?" | 측정 신뢰성 | 벤치마크 스크립트, 커밋 메시지의 수치 |
| 6. 장애 대응 | "Redis가 죽으면? 캐시 스탬피드/무효화 누락은 어떻게 막았나요? 실제 겪은 장애는?" | 실패 모드 사고 | fix/hotfix 커밋, 이슈 |
| 7. 확장/규모 | "트래픽 10배면 어디가 먼저 터지나요?" | 시스템 설계 연결 | 프로젝트 규모 정보 |
| 8. 회고 | "지금 다시 한다면 무엇을 바꾸나요?" | 성장·메타인지 | revert/리팩터 커밋 |
| 9. 협업/컬처핏 | "이 결정에 반대한 사람이 있었나요? 어떻게 합의했나요?" | 협업 방식 | PR 리뷰 코멘트(가능하면) |
| 10. 경계 확인 | "모르는 부분이라면 어떻게 확인하겠나요?" | 정직한 경계 | — |

생성 규칙
- **커밋 신호 → 질문 유형 매핑**: `fix|hotfix|incident` → 장애 대응, `perf|optimize|cache` → 수치 검증·트레이드오프, `migrate|replace|switch to` → 왜 그 기술, `revert` → 회고, 대규모 diff 단독 작성 → 소유권/동작 원리.
- 이력서 문장의 **동사 수준이 질문 높이를 정한다**: "사용함"은 1–2단, "설계·평가함"은 3–5단까지 파고든다 (follow-up ladder).
- 같은 문장에서 질문을 반복하지 말고, 사용자가 대답 못 한 단계부터 다음 세션을 시작한다.
- 모든 질문에 `의도(평가 포인트)`를 한 줄 붙인다 (당면행·MockLive 형식).
- 인성/컬처핏도 이력서 사건에 묶는다(갈등·장애·실패 커밋을 STAR 소재로 제안) — 일반 질문 목록에서 무작위로 고르지 않는다.

---

## 8. 공부자료 형식 추천

### 8.1 디렉터리 구조 (로컬, 마크다운)
```
interview-prep/<회사-직무>/
  00-plan.md              # 면접일 역산 일정, 4분류 우선순위표
  questions.md            # 질문 목록 (근거·의도·꼬리질문)
  notes/<topic-slug>.md   # 질문별/개념별 노트
  cards.tsv               # Anki 가져오기용
  log.jsonl               # 연습 결과(질문 id, 점수, 막힌 단계, 날짜)
```

### 8.2 질문 항목 형식 (`questions.md`)
```markdown
### Q-012 [프로젝트·수치검증] Redis 캐시 p95 800→120ms
- 근거: resume.md L14 · commit 3f2a1c9 "perf: cache product list" · src/product/cache.ts:22
- 의도: 측정 조건과 기준선을 알고 있는지
- 꼬리 1: 캐시 무효화는 언제·어떻게?
- 꼬리 2: 캐시 서버 장애 시 동작은?
- 우선순위: 반드시 깊게 (JD: "대용량 트래픽" 일치)
- 노트: notes/redis-cache.md
```

### 8.3 개념 노트 형식 (`notes/*.md`)
```markdown
# Redis 캐시 전략
## 3문장 요약 (정의 · 비교 · 적용)
## 내 프로젝트에서는          ← 코드 링크/커밋 근거, 실제 값
## 답변 뼈대 (불릿 3–5개, 완성 문장 금지)
## 예상 꼬리질문 & 내가 막힌 지점
## 모르는 경우 말하는 법      ← "확인은 필요하지만 ~로 추정"
## 출처                       ← 공식 문서/RFC/원저자 글 URL (확인일 기록)
```

### 8.4 플래시카드 (Anki TSV)
- 파일 맨 위 헤더 지시자로 추측을 없앤다: `#separator:tab`, `#html:true`, `#columns:...`, `#deck:...`, `#tags column:N`, `#guid column:N`. `#separator`는 `#columns`보다 먼저 와야 한다. UTF-8(BOM 없음). 필드 안 줄바꿈은 `<br>`. 재생성 시 중복을 막으려면 안정적인 guid 열을 둔다. (근거: [Anki Text Files 매뉴얼](https://docs.ankiweb.net/manual/importing/text-files), [헤더 정리글](https://dev.to/glenkit/anki-text-import-the-header-block-that-keeps-fields-from-breaking-39p8))
- 예시
```
#separator:tab
#html:true
#deck:Interview::회사A
#columns:guid	Front	Back	Source	Tags
#guid column:1
#tags column:5
q012-redis-metric	p95 800→120ms, 측정 조건은?	k6 50VU 5분, 로컬 docker, 캐시 미적용 기준선 동일 조건<br>운영 수치 없음을 밝힌다	commit 3f2a1c9	project perf
```
- 카드 원칙: 한 장에 한 사실(최소 정보), 앞면은 "질문형", 뒷면은 뼈대 키워드 + 출처. 긴 모범답안을 뒷면에 통째로 넣지 않는다.
- Anki 없는 사용자용 대안: Obsidian Spaced Repetition 플러그인(MIT, `Question::Answer` 한 줄 문법, FSRS/SM-2 지원) — [st3v3nmw/obsidian-spaced-repetition](https://github.com/st3v3nmw/obsidian-spaced-repetition). Obsidian→Anki 동기화는 [Obsidian_to_Anki](https://github.com/ObsidianToAnki/Obsidian_to_Anki)(GPL-3.0, 코드 번들 시 주의).
- 코드에서 `.apkg`를 직접 만들 땐 [genanki](https://github.com/kerrickstaley/genanki)(MIT).

### 8.5 간격 반복
- Anki는 23.10부터 SM-2와 FSRS 둘 다 제공 ([Anki FAQ](https://docs.ankiweb.net/faqs/what-spaced-repetition-algorithm)). FSRS는 카드마다 난이도·안정성·회상확률을 추적하고, 목표 기억률(Anki 기본 90%)에 맞춰 복습 시점을 정한다 ([FSRS 설명](https://spacedrepetition.info/algorithms/fsrs)).
- 우리 스크립트 자체 복습 큐가 필요하면 [py-fsrs](https://github.com/open-spaced-repetition/py-fsrs)(MIT)를 쓰고, `log.jsonl`의 Again/Hard/Good/Easy를 입력으로 넣는다.
- 면접일이 정해져 있으니 면접 전날까지 모든 "반드시 깊게" 카드가 최소 3회 복습되도록 하루 신규 카드 상한을 역산한다(설계 제안, 외부 근거 없음).

---

## 9. 하지 말 것

1. **답변 암기형 대본 생성 금지** — 완성 문장 모범답안을 외우게 하면 3단 이상 꼬리질문에서 무너진다. 뼈대(불릿)와 근거만 준다. (follow-up ladder: "높은 단계일수록 암기 답변이 도움이 안 된다", MockLive 사례: 같은 요약을 5번 반복한 지원자)
2. **출처 없는 개념 설명 금지** — 노트의 사실 진술에는 공식 문서/RFC/원저자 링크를 붙이고, 확인 못 한 건 "미확인"으로 표시. LLM이 말한 기술 사실은 공식 문서로 재확인 (프리터뷰 가이드도 같은 권고).
3. **수치·경험 지어내기 금지** — 이력서에 없는 성과를 만들어 주거나 사후에 그럴듯한 "선택 이유"를 창작하지 않는다. 측정 안 했으면 "안 했다"고 말하도록 안내.
4. **실시간 면접 중 답변 보조(copilot/stealth) 기능 금지** — Final Round AI·각종 "interview copilot" 계열의 핵심 기능이지만 부정행위이고 신뢰를 깎는다. 우리는 사전 준비 전용.
5. **라이선스 위반 번들 금지** — 무라이선스(DopplerHQ, WeareSoft, interview-skills, rehearse, empathetech 등)와 CC BY-NC(-SA)(ksundong) 본문을 질문 은행으로 복사하지 않는다. MIT/CC BY는 출처 고지 포함, CC BY-SA·GPL은 전파 조건 확인 후.
6. **일반 질문 은행 무작위 출제를 메인으로 삼지 말 것** — 차별점은 "내 코드·커밋에서 나온 질문"이다. 일반 CS 질문은 JD/이력서와 연결될 때만 넣는다.
7. **점수만 주는 피드백 금지** — 어느 단계(소유권/원리/결정/장애/측정)에서 막혔는지와 다음 복습 항목을 남긴다 (rehearse가 지적한 "텍스트 점수표만" 문제, 잡코리아 후기의 "내용 피드백 부족").
8. **민감정보 외부 전송 기본값 금지** — 이력서·코드는 로컬 처리 우선, 외부 LLM 호출 시 이름·연락처·회사 내부 코드 마스킹 옵션 제공 (사람인 약관의 "비식별 후 통계 활용" 조항 같은 리스크를 우리는 만들지 않는다).
9. **비언어(표정·시선) 분석에 투자하지 말 것** — 초기엔 범위 밖. 개발자 면접에서 떨어지는 지점은 대부분 내용 깊이다.
10. **한 번에 너무 많은 질문 던지지 말 것** — 한 번에 하나씩 묻고(InterviewCoach GPT 규칙), 세션당 문항 수 상한을 둔다.
