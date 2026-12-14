#!/usr/bin/env python3
"""raw/*.json 안의 문자열에서 민감한 값을 가린다(제자리 수정, 원본은 .bak 없이 덮어씀).

가리는 것: 이메일, 전화번호, API 키·토큰 형태, 사설/내부 호스트, 사용자가 지정한 사내 고유명사.
  python3 redact.py --dir ~/careerkit/raw --term 고객사A --term "Project Falcon" [--keep-email me@x.com]
"""
import argparse
import glob
import json
import os
import re

PATTERNS = [
    ("EMAIL", re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")),
    ("PHONE", re.compile(r"(?<![\w-])(?:\+82[- ]?1[016789]|01[016789])[- .]?\d{3,4}[- .]?\d{4}(?!\w)|(?<![\w-])0\d{1,2}[-.]\d{3,4}[-.]\d{4}(?!\w)")),
    ("TOKEN", re.compile(r"\b(?:sk-[A-Za-z0-9_-]{16,}|gh[pousr]_[A-Za-z0-9]{20,}|xox[abpr]-[A-Za-z0-9-]{10,}|AKIA[0-9A-Z]{16}|AIza[0-9A-Za-z_-]{30,})\b")),
    ("SECRET", re.compile(r"(?i)\b(password|passwd|secret|api[_-]?key|token)\s*[:=]\s*\S+")),
    ("HOST", re.compile(r"\b[\w-]+(?:\.[\w-]+)*\.(?:internal|corp|local|intra)\b")),
    ("IP", re.compile(r"\b(?:10|172\.(?:1[6-9]|2\d|3[01])|192\.168)(?:\.\d{1,3}){2,3}\b")),
]


def make_redactor(terms, keep):
    term_res = [re.compile(re.escape(t), re.IGNORECASE) for t in terms if t.strip()]
    keep = {k.lower() for k in keep}

    def redact(s, counter):
        for label, rx in PATTERNS:
            def sub(m, label=label):
                if m.group(0).lower() in keep:
                    return m.group(0)
                counter[label] = counter.get(label, 0) + 1
                return f"[{label}]"
            s = rx.sub(sub, s)
        for rx in term_res:
            s, n = rx.subn("[사내명]", s)
            if n:
                counter["TERM"] = counter.get("TERM", 0) + n
        return s
    return redact


def walk(obj, fn, counter):
    if isinstance(obj, str):
        return fn(obj, counter)
    if isinstance(obj, list):
        return [walk(x, fn, counter) for x in obj]
    if isinstance(obj, dict):
        return {k: walk(v, fn, counter) for k, v in obj.items()}
    return obj


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dir", default=os.path.expanduser("~/careerkit/raw"))
    ap.add_argument("--term", action="append", default=[], help="가릴 사내 고유명사(고객사·내부 프로젝트명)")
    ap.add_argument("--keep", action="append", default=[], help="가리지 않을 값(본인 공개 이메일 등)")
    args = ap.parse_args()
    fn = make_redactor(args.term, args.keep)
    for path in sorted(glob.glob(os.path.join(args.dir, "*.json"))):
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        counter = {}
        # 수집 메타(authors 등)는 본인 확인용이라 그대로 둔다
        meta = {k: data.pop(k) for k in ("authors", "collected_at") if k in data}
        redacted = walk(data, fn, counter)
        redacted.update(meta)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(redacted, f, ensure_ascii=False, indent=1)
        print(f"{os.path.basename(path)}: {counter or '가릴 것 없음'}")


if __name__ == "__main__":
    main()
