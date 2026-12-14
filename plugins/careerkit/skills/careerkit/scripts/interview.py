#!/usr/bin/env python3
"""interview.json → 질문지(questions.md) + Anki 카드(cards.tsv) + 학습 계획(plan.md).

  python3 interview.py build --interview ~/careerkit/interview.json --out ~/careerkit/out/interview
  python3 interview.py next  --interview ~/careerkit/interview.json [--n 3]      # 오늘 연습할 질문
  python3 interview.py log   --interview ~/careerkit/interview.json Q-003 again|hard|good|easy [--stuck 원리]

연습 기록은 interview.json 옆 practice.jsonl 에 쌓인다. 복습 간격은 단순 상자(Leitner) 방식:
again→오늘 다시, hard→1일, good→상자 한 칸 위(1·3·7·14일), easy→두 칸 위.
형식은 references/interview-guide.md 참고.
"""
import argparse
import hashlib
import json
import os
import sys
from datetime import date, datetime, timedelta

PRIORITY = {"must": "반드시 깊게", "mine": "지뢰(써 놓고 설명 못 할 것)", "weak": "약점", "bonus": "가산점"}
PRIORITY_ORDER = ["mine", "must", "weak", "bonus"]
TYPES = {"ownership": "소유권", "mechanism": "동작 원리", "why": "왜 그 기술", "tradeoff": "트레이드오프",
         "metric": "수치 검증", "failure": "장애 대응", "scale": "확장", "retro": "회고",
         "collab": "협업·컬처핏", "boundary": "경계 확인", "concept": "기술 개념", "design": "시스템 설계"}
BOXES = [0, 1, 3, 7, 14]


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def guid(q):
    # 질문 id + 문구로 고정 ID → 다시 만들어도 Anki에서 같은 카드로 갱신된다
    return "ck-" + hashlib.sha1(f'{q["id"]}|{q["question"]}'.encode()).hexdigest()[:12]


def tsv_cell(s):
    return str(s or "").replace("\t", " ").replace("\r", "").replace("\n", "<br>")


def build(iv, out):
    os.makedirs(out, exist_ok=True)
    t = iv.get("target", {})
    qs = sorted(iv["questions"], key=lambda q: (PRIORITY_ORDER.index(q.get("priority", "bonus")), q["id"]))
    title = " · ".join(x for x in (t.get("company"), t.get("role")) if x) or "예상 면접 질문"
    L = [f"# {title}", ""]
    if t.get("interview_date"):
        L += [f'면접일: {t["interview_date"]}', ""]
    L += ["답은 외우지 말고 뼈대와 근거만 기억한다. 꼬리질문은 아래로 갈수록 깊다.", ""]
    for pr in PRIORITY_ORDER:
        group = [q for q in qs if q.get("priority", "bonus") == pr]
        if not group:
            continue
        L += [f"## {PRIORITY[pr]} ({len(group)})", ""]
        for q in group:
            L.append(f'### {q["id"]} [{TYPES.get(q.get("type"), q.get("type", ""))}] {q["question"]}')
            if q.get("evidence"):
                L.append(f'- 근거: {" · ".join(q["evidence"])}')
            if q.get("intent"):
                L.append(f'- 의도: {q["intent"]}')
            for i, f in enumerate(q.get("ladder", []), 1):
                L.append(f"- 꼬리 {i}: {f}")
            if q.get("skeleton"):
                L.append("- 답변 뼈대:")
                L += [f"  - {s}" for s in q["skeleton"]]
            if q.get("note"):
                L.append(f'- 공부 노트: {q["note"]}')
            L.append("")
    with open(os.path.join(out, "questions.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(L).rstrip() + "\n")

    deck = "Interview::" + (t.get("company") or "careerkit")
    rows = ["#separator:tab", "#html:true", f"#deck:{deck}", "#columns:guid\tFront\tBack\tSource\tTags",
            "#guid column:1", "#tags column:5"]
    n = 0
    for q in qs:
        card = q.get("card") or {}
        front = card.get("front") or q["question"]
        back = card.get("back") or "<br>".join(q.get("skeleton", []))
        if not back:
            continue
        tags = " ".join(filter(None, [q.get("priority"), q.get("type"), q.get("project_id")]))
        rows.append("\t".join([guid(q), tsv_cell(front), tsv_cell(back), tsv_cell(" · ".join(q.get("evidence", [])[:2])), tags]))
        n += 1
    with open(os.path.join(out, "cards.tsv"), "w", encoding="utf-8") as f:
        f.write("\n".join(rows) + "\n")

    plan = plan_md(iv, qs)
    with open(os.path.join(out, "plan.md"), "w", encoding="utf-8") as f:
        f.write(plan)
    print(f"질문 {len(qs)}개 → {out}/questions.md, 카드 {n}장 → cards.tsv, 계획 → plan.md")


def plan_md(iv, qs):
    t = iv.get("target", {})
    L = ["# 학습 계획", ""]
    d = t.get("interview_date")
    try:
        days = (date.fromisoformat(d) - date.today()).days if d else None
    except ValueError:
        days = None
    must = [q for q in qs if q.get("priority") in ("mine", "must")]
    rest = [q for q in qs if q.get("priority") not in ("mine", "must")]
    rounds = 3
    if days is None or days <= 0:
        # 면접일이 없으면 하루 5문항 고정, 한 바퀴 도는 날 수만 알려준다
        per_day = 5
        L += [f"면접일이 없거나 지났다. 하루 {per_day}문항씩, 지뢰·반드시 깊게부터 — 한 바퀴 약 {-(-len(qs) // per_day)}일.",
              "면접일이 잡히면 interview.json target.interview_date 를 넣고 다시 만든다.", ""]
    else:
        # 반드시 깊게 문항이 면접 전날까지 3번 돌도록 하루 분량을 역산
        per_day = max(3, -(-(len(must) * rounds + len(rest)) // max(1, days - 1)))
        L += [f"남은 날: {days}일 · 하루 약 {per_day}문항(지뢰·반드시 깊게는 {rounds}회 반복)", ""]
    notes = sorted({q["note"] for q in qs if q.get("note")})
    if notes:
        L += ["## 먼저 읽을 노트", ""] + [f"- {n}" for n in notes] + [""]
    L += ["## 순서", "", "1. 지뢰 문항: 설명 못 하면 이력서에서 빼거나 표현을 낮춘다.",
          "2. 반드시 깊게: 꼬리 3단까지 소리 내어 답해 보고 막힌 단계를 기록(`interview.py log`).",
          "3. 약점·가산점: 노트 3문장 요약만 확인.", "4. 전날: `interview.py next --n 10`으로 막혔던 것만 다시.", ""]
    return "\n".join(L)


def practice_path(ivpath):
    return os.path.join(os.path.dirname(os.path.abspath(ivpath)), "practice.jsonl")


def read_log(ivpath):
    p = practice_path(ivpath)
    state = {}
    if os.path.exists(p):
        with open(p, encoding="utf-8") as f:
            for line in f:
                r = json.loads(line)
                state[r["id"]] = r
    return state


def cmd_next(iv, ivpath, n):
    state = read_log(ivpath)
    today = date.today()
    due = []
    for q in iv["questions"]:
        s = state.get(q["id"])
        if not s:
            due.append((0, PRIORITY_ORDER.index(q.get("priority", "bonus")), q, None))
            continue
        if date.fromisoformat(s["due"]) <= today:
            due.append((1, PRIORITY_ORDER.index(q.get("priority", "bonus")), q, s))
    # 막혔던 것(again/hard) → 새 문항 → 나머지, 우선순위 순
    due.sort(key=lambda x: (0 if x[3] and x[3]["grade"] in ("again", "hard") else 1 if x[3] is None else 2, x[1]))
    if not due:
        print("오늘 할 복습 없음")
        return
    for _, _, q, s in due[:n]:
        tail = f' (지난번 {s["grade"]}, 막힌 곳: {s.get("stuck") or "-"})' if s else " (처음)"
        print(f'{q["id"]} {q["question"]}{tail}')


def cmd_log(iv, ivpath, qid, grade, stuck):
    ids = {q["id"] for q in iv["questions"]}
    if qid not in ids:
        sys.exit(f"{qid} 질문이 없다")
    prev = read_log(ivpath).get(qid, {})
    box = prev.get("box", 0)
    if grade == "again":
        box, gap = 0, 0
    elif grade == "hard":
        box, gap = max(0, box), 1
    elif grade == "good":
        box = min(len(BOXES) - 1, box + 1)
        gap = BOXES[box]
    else:
        box = min(len(BOXES) - 1, box + 2)
        gap = BOXES[box]
    rec = {"id": qid, "grade": grade, "stuck": stuck, "box": box,
           "at": datetime.now().isoformat(timespec="seconds"), "due": (date.today() + timedelta(days=gap)).isoformat()}
    with open(practice_path(ivpath), "a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    print(f"{qid}: {grade}, 다음 복습 {rec['due']}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("build", "next", "log"):
        s = sub.add_parser(name)
        s.add_argument("--interview", default=os.path.expanduser("~/careerkit/interview.json"))
        if name == "build":
            s.add_argument("--out", default=os.path.expanduser("~/careerkit/out/interview"))
        if name == "next":
            s.add_argument("--n", type=int, default=5)
        if name == "log":
            s.add_argument("qid")
            s.add_argument("grade", choices=["again", "hard", "good", "easy"])
            s.add_argument("--stuck", help="막힌 단계: 소유권/원리/결정/장애/측정 등")
    a = ap.parse_args()
    iv = load(a.interview)
    if a.cmd == "build":
        build(iv, a.out)
    elif a.cmd == "next":
        cmd_next(iv, a.interview, a.n)
    else:
        cmd_log(iv, a.interview, a.qid, a.grade, a.stuck)


if __name__ == "__main__":
    main()
