#!/usr/bin/env python3
"""수집한 원본(raw/)을 지운다. --all 이면 산출물(out/)과 evidence까지 전부 지운다.
  python3 purge.py [--base ~/careerkit] [--all] [--yes]
"""
import argparse
import os
import shutil


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default=os.path.expanduser("~/careerkit"))
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--yes", action="store_true")
    a = ap.parse_args()
    targets = [os.path.join(a.base, "raw")]
    if a.all:
        targets = [a.base]
    targets = [t for t in targets if os.path.exists(t)]
    if not targets:
        print("지울 것이 없다.")
        return
    print("삭제 대상:", *targets, sep="\n  ")
    if not a.yes and input("정말 지울까? (y/N) ").strip().lower() != "y":
        print("취소")
        return
    for t in targets:
        shutil.rmtree(t)
    print("삭제 완료")


if __name__ == "__main__":
    main()
