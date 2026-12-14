#!/usr/bin/env python3
"""로컬 git 저장소에서 '내가 쓴 커밋'의 메타데이터를 모은다. 코드 본문은 읽지 않는다.

사용:
  python3 collect_git.py --root ~/work --root ~/hero --out ~/careerkit/raw/git.json
  python3 collect_git.py --repo ~/work/api-server --author me@company.com

출력(JSON): 저장소별 기간·커밋 수·추가/삭제 줄·언어 비율·자주 바꾼 경로·커밋 제목 목록.
"""
import argparse
import collections
import json
import os
import subprocess
import sys
from datetime import datetime, timezone

EXT_LANG = {
    ".kt": "Kotlin", ".kts": "Kotlin", ".java": "Java", ".py": "Python", ".ts": "TypeScript",
    ".tsx": "TypeScript", ".js": "JavaScript", ".jsx": "JavaScript", ".go": "Go", ".rs": "Rust",
    ".rb": "Ruby", ".php": "PHP", ".swift": "Swift", ".m": "Objective-C", ".c": "C", ".h": "C",
    ".cpp": "C++", ".cc": "C++", ".cs": "C#", ".scala": "Scala", ".dart": "Dart", ".sql": "SQL",
    ".vue": "Vue", ".svelte": "Svelte", ".astro": "Astro", ".css": "CSS", ".scss": "CSS",
    ".html": "HTML", ".sh": "Shell", ".tf": "Terraform", ".gradle": "Gradle", ".proto": "Protobuf",
    ".yaml": "YAML", ".yml": "YAML",
}
SKIP_DIRS = {"node_modules", ".gradle", "build", "dist", ".venv", "venv", "Pods", ".next", "target", "vendor"}
MAX_SUBJECTS = 300


def run(cmd, cwd):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, errors="replace")
    return r.stdout if r.returncode == 0 else ""


def find_repos(root, max_depth=4):
    root = os.path.expanduser(root)
    base = root.rstrip(os.sep).count(os.sep)
    for dirpath, dirnames, _ in os.walk(root):
        if ".git" in dirnames or os.path.isfile(os.path.join(dirpath, ".git")):
            yield dirpath
            dirnames[:] = []
            continue
        if dirpath.count(os.sep) - base >= max_depth:
            dirnames[:] = []
            continue
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS and not d.startswith(".")]


def default_authors():
    out = set()
    e = run(["git", "config", "--global", "user.email"], os.getcwd()).strip()
    if e:
        out.add(e.lower())
    return out


def analyze(repo, authors, since):
    remote = run(["git", "remote", "get-url", "origin"], repo).strip()
    # 커밋 구분자 + numstat
    fmt = "\x1e%H\x1f%aI\x1f%ae\x1f%s"
    cmd = ["git", "log", "--all", "--no-merges", f"--format={fmt}", "--numstat"]
    if since:
        cmd.append(f"--since={since}")
    raw = run(cmd, repo)
    commits, adds, dels = [], 0, 0
    lang = collections.Counter()
    paths = collections.Counter()
    seen = set()
    for block in raw.split("\x1e"):
        if not block.strip():
            continue
        head, *stat_lines = block.split("\n")
        parts = head.split("\x1f")
        if len(parts) != 4:
            continue
        sha, date, email, subject = parts
        if authors and email.lower() not in authors:
            continue
        if sha in seen:
            continue
        seen.add(sha)
        commits.append({"sha": sha[:10], "date": date, "subject": subject})
        for ln in stat_lines:
            cols = ln.split("\t")
            if len(cols) != 3:
                continue
            a, d, p = cols
            a = int(a) if a.isdigit() else 0
            d = int(d) if d.isdigit() else 0
            adds += a
            dels += d
            ext = os.path.splitext(p)[1].lower()
            if ext in EXT_LANG:
                lang[EXT_LANG[ext]] += a + d
            top = "/".join(p.split("/")[:2])
            paths[top] += 1
    if not commits:
        return None
    commits.sort(key=lambda c: c["date"])
    total_lang = sum(lang.values()) or 1
    by_month = collections.Counter(c["date"][:7] for c in commits)
    return {
        "repo": os.path.basename(repo.rstrip(os.sep)),
        "path": repo,
        "remote": remote,
        "first_commit": commits[0]["date"],
        "last_commit": commits[-1]["date"],
        "commit_count": len(commits),
        "lines_added": adds,
        "lines_deleted": dels,
        "languages": {k: round(v / total_lang, 3) for k, v in lang.most_common(8)},
        "top_paths": [p for p, _ in paths.most_common(15)],
        "active_months": dict(sorted(by_month.items())),
        "subjects": [f'{c["date"][:10]} {c["sha"]} {c["subject"]}' for c in commits[-MAX_SUBJECTS:]],
        "subjects_truncated": len(commits) > MAX_SUBJECTS,
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", action="append", default=[], help="이 폴더 아래 저장소를 찾는다(여러 번 가능)")
    ap.add_argument("--repo", action="append", default=[], help="저장소 하나를 직접 지정(여러 번 가능)")
    ap.add_argument("--author", action="append", default=[], help="내 커밋 이메일(여러 번 가능). 기본: git config user.email")
    ap.add_argument("--exclude", action="append", default=[], help="제외할 저장소 이름(회사 비공개 등)")
    ap.add_argument("--since", help="예: 2022-01-01")
    ap.add_argument("--out", default=os.path.expanduser("~/careerkit/raw/git.json"))
    args = ap.parse_args()

    authors = {a.lower() for a in args.author} or default_authors()
    if not authors:
        sys.exit("내 커밋 이메일을 알 수 없다. --author 로 지정해줘.")
    repos = [os.path.expanduser(r) for r in args.repo]
    for root in args.root:
        repos.extend(find_repos(root))
    if not repos:
        sys.exit("--root 또는 --repo 로 저장소를 지정해줘.")

    results, skipped, seen_common = [], [], set()
    for repo in sorted(set(repos)):
        name = os.path.basename(repo.rstrip(os.sep))
        if name in args.exclude:
            skipped.append(name)
            continue
        # git worktree는 같은 저장소라 한 번만 센다
        common = os.path.realpath(os.path.join(repo, run(["git", "rev-parse", "--git-common-dir"], repo).strip() or ".git"))
        if common in seen_common:
            continue
        seen_common.add(common)
        r = analyze(os.path.dirname(common) if os.path.basename(common) == ".git" else repo, authors, args.since)
        if r:
            results.append(r)
    results.sort(key=lambda r: r["last_commit"], reverse=True)
    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump({
            "collected_at": datetime.now(timezone.utc).isoformat(),
            "authors": sorted(authors),
            "excluded": skipped,
            "repos": results,
        }, f, ensure_ascii=False, indent=1)
    print(f"저장소 {len(results)}개(내 커밋 있는 것) → {args.out}")
    for r in results[:20]:
        print(f'  {r["repo"]}: {r["commit_count"]}커밋, {r["first_commit"][:10]}~{r["last_commit"][:10]}, {list(r["languages"])[:3]}')


if __name__ == "__main__":
    main()
