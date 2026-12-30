"""Rewrites the "Pushed lately" list in README.md from the GitHub API.

Run daily by .github/workflows/refresh.yml. Lists the 5 most recently pushed
public repos that aren't forks or archived, skipping the ones in SKIP.
"""
import datetime as dt, json, os, re, sys, urllib.request
from pathlib import Path

USER = "amanetize"
SKIP = {"amanetize", "code", "label", "promptwars_warmup"}
README = Path(__file__).resolve().parent.parent / "README.md"

def fetch():
    req = urllib.request.Request(f"https://api.github.com/users/{USER}/repos?sort=pushed&per_page=50&type=owner",
                                 headers={"Accept": "application/vnd.github+json"})
    if os.environ.get("GITHUB_TOKEN"):
        req.add_header("Authorization", f"Bearer {os.environ['GITHUB_TOKEN']}")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

def lines(repos):
    keep = [r for r in repos if not r["fork"] and not r["private"] and not r.get("archived") and r["name"] not in SKIP][:5]
    out = []
    for r in keep:
        day = dt.datetime.fromisoformat(r["pushed_at"].replace("Z", "+00:00")).strftime("%b %-d, %Y")
        out.append(f"- [{r['name']}]({r['html_url']}) · {day}")
    return "\n".join(out)

def main():
    repos = json.load(open(sys.argv[1])) if len(sys.argv) > 1 else fetch()
    text = README.read_text()
    new = re.sub(r"(<!-- RECENT:START -->).*?(<!-- RECENT:END -->)",
                 lambda m: f"{m.group(1)}\n{lines(repos)}\n{m.group(2)}", text, flags=re.S)
    README.write_text(new)

if __name__ == "__main__":
    main()
