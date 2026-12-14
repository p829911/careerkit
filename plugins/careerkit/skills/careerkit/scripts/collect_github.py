#!/usr/bin/env python3
"""GitHub에서 '내 활동' 메타데이터를 모은다(gh CLI 로그인 필요). 다른 사람 코드는 읽지 않는다.

사용:
  python3 collect_github.py --out ~/careerkit/raw/github.json [--include-private] [--exclude-owner my-company]

모으는 것: 프로필, 내 저장소(포크 제외), 내가 연 PR(제목·본문 앞부분·변경량), 리뷰한 PR 수, 연도별 기여 요약.
비공개 저장소 PR은 --include-private 일 때만 넣는다.
"""
import argparse
import json
import os
import subprocess
import sys
from datetime import datetime, timezone
from typing import Any


def gh(args) -> Any:
    r = subprocess.run(["gh", *args], capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(r.stderr.strip()[:300])
    if not r.stdout.strip():
        raise RuntimeError(f"gh {' '.join(args[:2])}: 빈 응답")
    return json.loads(r.stdout)


def graphql(query, **vars_):
    args = ["api", "graphql", "-f", f"query={query}"]
    for k, v in vars_.items():
        args += ["-F", f"{k}={v}"]
    return gh(args)["data"]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default=os.path.expanduser("~/careerkit/raw/github.json"))
    ap.add_argument("--include-private", action="store_true", help="비공개 저장소 PR도 포함")
    ap.add_argument("--exclude-owner", action="append", default=[], help="제외할 조직/소유자")
    ap.add_argument("--limit", type=int, default=500, help="PR 최대 개수")
    args = ap.parse_args()

    try:
        me = gh(["api", "user"])
    except Exception as e:
        sys.exit(f"gh 로그인이 필요하다(gh auth login): {e}")
    login = me["login"]

    repos = gh(["repo", "list", login, "--limit", "200", "--source",
                "--json", "nameWithOwner,description,isPrivate,primaryLanguage,stargazerCount,createdAt,pushedAt,url,repositoryTopics"])
    if not args.include_private:
        repos = [r for r in repos if not r["isPrivate"]]

    prs = gh(["search", "prs", "--author", "@me", "--limit", str(args.limit),
              "--json", "title,body,repository,createdAt,closedAt,state,url,isDraft"])
    excl = {o.lower() for o in args.exclude_owner}
    kept = []
    for p in prs:
        owner = p["repository"]["nameWithOwner"].split("/")[0].lower()
        if owner in excl:
            continue
        kept.append({
            "repo": p["repository"]["nameWithOwner"],
            "title": p["title"],
            "body_head": (p.get("body") or "")[:600],
            "created": p["createdAt"],
            "state": p["state"],
            "url": p["url"],
        })
    # 비공개 여부는 search 결과에 없어서 저장소 가시성으로 거른다
    if not args.include_private:
        vis = {}
        for name in {p["repo"] for p in kept}:
            try:
                vis[name] = gh(["api", f"repos/{name}", "--jq", "{private: .private}"])["private"]
            except Exception:
                vis[name] = True  # 볼 수 없으면 보수적으로 제외
        kept = [p for p in kept if not vis.get(p["repo"], True)]

    years = {}
    created_year = int(me["created_at"][:4])
    for y in range(created_year, datetime.now().year + 1):
        q = """query($login:String!,$from:DateTime!,$to:DateTime!){user(login:$login){
          contributionsCollection(from:$from,to:$to){totalCommitContributions totalPullRequestContributions
          totalPullRequestReviewContributions totalIssueContributions restrictedContributionsCount}}}"""
        try:
            c = graphql(q, login=login, **{"from": f"{y}-01-01T00:00:00Z", "to": f"{y}-12-31T23:59:59Z"})
            years[y] = c["user"]["contributionsCollection"]
        except Exception:
            pass

    out = {
        "collected_at": datetime.now(timezone.utc).isoformat(),
        "profile": {k: me.get(k) for k in ("login", "name", "bio", "blog", "location", "company", "html_url", "created_at", "public_repos", "followers")},
        "repos": repos,
        "pull_requests": kept,
        "contributions_by_year": years,
        "include_private": args.include_private,
        "excluded_owners": sorted(excl),
    }
    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print(f"{login}: 저장소 {len(repos)}개, PR {len(kept)}개, 연도 {len(years)}개 → {args.out}")


if __name__ == "__main__":
    main()
