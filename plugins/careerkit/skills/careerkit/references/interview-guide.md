# 면접 질문·공부자료 만드는 법

출처: research/interview-prep-tools.md 6~9장.

## interview.json
```json
{
  "target": {"company": "회사", "role": "백엔드", "interview_date": "2027-01-10", "jd": "jd.md"},
  "questions": [{
    "id": "Q-001",
    "project_id": "dispatch-split",
    "type": "metric",
    "priority": "must",
    "question": "피크 대기 p95 4.2초 → 0.9초, 어떤 조건에서 쟀나요?",
    "intent": "측정 조건과 기준선을 아는지",
    "evidence": ["PR #412", "commit 3f2a1c9"],
    "ladder": ["기준선은 같은 부하였나?", "평균이 아니라 p95를 본 이유?", "개선 후 새로 생긴 병목은?"],
    "skeleton": ["Datadog APM, 점심 11:30~13:00 2주 비교", "배포 전후 같은 요일", "재시도 토픽 지연은 별도 모니터"],
    "note": "notes/kafka-partitioning.md",
    "card": {"front": "p95 개선 측정 조건?", "back": "APM 2주 비교<br>같은 요일 피크"}
  }]
}
```
- `type`: ownership 소유권 · mechanism 동작 원리 · why 왜 그 기술 · tradeoff · metric 수치 검증 · failure 장애 · scale 확장 · retro 회고 · collab 협업·컬처핏 · boundary 경계 확인 · concept 기술 개념 · design 시스템 설계
- `priority`: `mine` 지뢰(써 놓고 설명 못 할 것) · `must` 반드시 깊게(공고와 겹침) · `weak` 약점(공고에 있는데 경험 얕음) · `bonus` 가산점

## 질문 만들기
1. **이력서 문장마다** 아래 유형 중 맞는 것 2~4개, 각 질문에 꼬리 2~3단.
2. **꼬리 사다리**: 내가 한 부분 → 동작 원리 → 왜 그 기술·대안 → 장애 → 측정. 이력서 동사가 "사용"이면 1~2단, "설계·도입·개선"이면 3~5단까지.
3. **커밋 신호 → 유형**: `fix|hotfix|incident` → 장애, `perf|optimize|cache` → 수치·트레이드오프, `migrate|replace|switch` → 왜 그 기술, `revert` → 회고, 큰 diff 단독 작성 → 소유권·동작 원리.
4. **AI 에이전트가 만든 커밋**이 많은 프로젝트는 소유권·동작 원리를 특히 깊게 판다(설명 못 하면 지뢰).
5. 수치 질문은 기준선·측정 환경·p95/평균·기간을 묻는다.
6. 인성·컬처핏도 이력서 사건(장애·갈등·실패)에 묶는다. 일반 질문 은행에서 무작위로 뽑지 않는다.
7. 공고가 있으면 4분류로 우선순위를 매긴다. 한 프로젝트에 질문이 몰리지 않게 한다.
8. 모든 질문에 의도 한 줄과 근거(커밋·PR·이력서 줄)를 붙인다.

## 공부 노트 (`out/interview/notes/<주제>.md`)
질문에 나온 기술 개념마다 하나:
```markdown
# Kafka 파티셔닝
## 3문장 요약 (정의 · 비교 · 적용)
## 내 프로젝트에서는        ← 커밋·PR 근거, 실제 설정값
## 답변 뼈대                ← 불릿 3~5개, 완성 문장 금지
## 예상 꼬리질문
## 모르면 이렇게 말한다      ← "확인은 필요하지만 ~로 알고 있다"
## 출처                     ← 공식 문서·RFC 링크 + 확인일
```
- 기술 사실은 공식 문서로 확인하고 링크를 단다. 확인 못 한 건 "미확인"이라고 쓴다.
- 일반 CS 질문 자료가 필요하면 MIT 라이선스인 gyoogle/tech-interview-for-developer, JaeYeopHan/Interview_Question_for_Beginner, CC BY 4.0인 donnemartin/system-design-primer만 출처 표기와 함께 인용한다. 라이선스 없거나 NC인 자료는 복사하지 않는다.

## 연습
- `interview.py next`로 오늘 질문을 뽑아 **한 번에 하나씩** 묻는다. 답을 들은 뒤 피드백(어느 단계에서 막혔는지 + 다음에 볼 노트)을 주고 `interview.py log Q-001 hard --stuck 측정`.
- 연습 모드(문항마다 피드백) / 실전 모드(끝에 총평)를 사용자가 고르게 한다.
- 점수만 주지 않는다. 막힌 단계와 다음 복습 항목을 남긴다.

## 하지 말 것
- 외울 모범답안(완성 문장) — 뼈대와 근거만.
- 출처 없는 개념 설명, 경험·수치 지어내기, 사후에 그럴듯한 "선택 이유" 창작.
- 면접 중 실시간 답변 보조. 사전 준비 전용이다.
- 표정·시선 분석.
