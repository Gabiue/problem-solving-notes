"""Create a LeetCode stub file with the official starter code.

Usage:
    python3 scripts/new_problem.py <url|slug> ["summary line" ...] [--lang pandas]
    xclip -o | python3 scripts/new_problem.py      # pasted page text on stdin
"""

import argparse
import json
import re
import sys
import urllib.request
from pathlib import Path

LANGS = {  # LeetCode langSlug -> (folder, extension, comment prefix)
    "python3": ("Python", "py", "#"),
    "pandas": ("Pandas", "py", "#"),
    "mysql": ("MySQL", "sql", "--"),
    "csharp": ("Csharp", "cs", "//"),
}
QUERY = """query q($slug: String!) { question(titleSlug: $slug) {
  questionFrontendId title difficulty codeSnippets { langSlug code } } }"""


def find_slug(text: str) -> str:
    # the problem title link has no query string; daily-question links do
    m = (re.search(r"\[\d+\. [^\]]+\]\(https://leetcode\.com/problems/([\w-]+)/\)", text)
         or re.search(r"leetcode\.com/problems/([\w-]+)", text)
         or re.fullmatch(r"\s*([\w-]+)\s*", text))
    if not m:
        sys.exit("could not find a LeetCode problem in the input")
    return m.group(1)


def fetch(slug: str) -> dict:
    req = urllib.request.Request(
        "https://leetcode.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"slug": slug}}).encode(),
        # LeetCode answers 403 to urllib's default User-Agent
        headers={"Content-Type": "application/json", "Referer": "https://leetcode.com", "User-Agent": "Mozilla/5.0"},
    )
    with urllib.request.urlopen(req, timeout=15) as r:
        q = json.load(r)["data"]["question"]
    if not q:
        sys.exit(f"problem not found: {slug}")
    return q


def main():
    p = argparse.ArgumentParser()
    p.add_argument("problem", nargs="?", default="-", help="URL, slug, or - to read pasted text from stdin")
    p.add_argument("summary", nargs="*", help="summary comment lines")
    p.add_argument("--lang", default="python3", choices=LANGS)
    a = p.parse_args()

    slug = find_slug(sys.stdin.read() if a.problem == "-" else a.problem)
    q = fetch(slug)
    folder, ext, c = LANGS[a.lang]
    api_lang = "pythondata" if a.lang == "pandas" else a.lang
    code = next((s["code"] for s in q["codeSnippets"] if s["langSlug"] == api_lang), None)
    if code is None:
        sys.exit(f"no {a.lang} starter code for {slug}")
    if ext == "py" and not code.splitlines()[-1].strip():
        code += "pass"  # the snippet ends with an indented empty body

    words = re.findall(r"[A-Za-z0-9']+", q["title"])
    name = "".join(w.replace("'", "")[:1].upper() + w.replace("'", "")[1:] for w in words)
    path = Path(__file__).resolve().parent.parent / "leetCode" / folder / f"{q['questionFrontendId']}-{name}.{ext}"
    if path.exists():
        sys.exit(f"already exists: {path}")

    header = [f"{c} {q['questionFrontendId']}. {q['title']} ({q['difficulty']})",
              f"{c} https://leetcode.com/problems/{slug}/"] + [f"{c} {line}" for line in a.summary]
    path.write_text("\n".join(header) + "\n\n" + code.rstrip() + "\n")
    print(path)


if __name__ == "__main__":
    main()
