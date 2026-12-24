"""Create a DSA problem folder from the master sheet (no network required)."""
import argparse
import re
from pathlib import Path

from update_progress import ROOT, load_master, locate_folders

TEMPLATES = ROOT / "templates"


def fill_templates(row, pattern=""):
    pid = int(row["id"])
    name, difficulty, topic = row["title"], row["difficulty"], row["topic"]
    sheet = ", ".join(title for flag,title in (
        ("neetcode_150", "NeetCode 150"), ("leetcode_150", "LeetCode Top Interview 150")
    ) if row[flag] == "Yes") or "Additional Problem"
    solution = (TEMPLATES / "solution.py").read_text(encoding="utf-8-sig")
    readme = (TEMPLATES / "README.md").read_text(encoding="utf-8-sig")
    replacements = {"[ID]": str(pid), "[Problem Name]": name,
                    "[Difficulty]": difficulty, "[Topic]": topic,
                    "[Pattern]": pattern, "[Sheets]": sheet, "(URL)": f"({row['url']})"}
    for placeholder, value in replacements.items():
        solution = solution.replace(placeholder, value)
        readme = readme.replace(placeholder, value)
    for label, value in (("Difficulty", difficulty), ("Topic", topic),
                         ("Pattern", pattern), ("Sheets", sheet)):
        # Works with the original blank field template and placeholder variants.
        readme = re.sub(rf"^\*\*{label}:\*\*[^\n]*$", lambda _: f"**{label}:** {value}",
                        readme, flags=re.M)
    if not re.search(r"^\*\*Status:\*\*", readme, flags=re.M):
        lines = readme.splitlines()
        position = 1 if lines and lines[0].startswith("# ") else 0
        lines[position:position] = ["", "**Status:** In progress"]
        readme = "\n".join(lines) + "\n"
    return solution, readme


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("id", type=int, nargs="?", help="LeetCode problem ID, e.g. 217")
    parser.add_argument("--pattern", default="", help="Optional pattern, e.g. 'Hash Set'")
    parser.add_argument("--list-topic", type=int, metavar="N", help="Show problems in topic N (1–18)")
    args = parser.parse_args()
    try:
        rows = load_master()
        if args.list_topic is not None:
            found = [r for r in rows if int(r["topic_number"]) == args.list_topic]
            if not found:
                raise ValueError("Topic must be between 1 and 18.")
            for row in found:
                flag = ("NC + LC" if row["neetcode_150"] == row["leetcode_150"] == "Yes"
                        else "NC" if row["neetcode_150"] == "Yes" else "LC")
                print(f"{row['id']:>5}  {row['difficulty']:<6}  {row['title']}  [{flag}]")
            return
        pid = args.id if args.id is not None else int(input("LeetCode problem ID: ").strip())
        if pid <= 0:
            raise ValueError("Problem ID must be positive.")
        matches = locate_folders(pid)
        if matches:
            print("Existing problem folder(s); no files changed:")
            for path in matches:
                print(path.relative_to(ROOT))
            return
        row = next((r for r in rows if int(r["id"]) == pid), None)
        if row is None:
            raise ValueError(f"LC {pid} is not in either sheet. Add its verified metadata to master_problems.csv first.")
        # Read templates first; do not create a folder if they are missing.
        solution, readme = fill_templates(row, args.pattern)
        folder = ROOT / row["folder"]
        folder.mkdir(parents=True, exist_ok=False)
        try:
            (folder / "solution.py").write_text(solution, encoding="utf-8")
            (folder / "README.md").write_text(readme, encoding="utf-8")
        except OSError:
            print(f"Partial folder may exist at {folder}; inspect before retrying.")
            raise
        print(f"Created: {folder.relative_to(ROOT)}")
        print(f"Problem: {row['title']} | {row['difficulty']} | {row['topic']}")
        print(f"URL: {row['url']}")
        print("Status: In progress; mark solved only after review.")
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(1, f"Error: {exc}\n")


if __name__ == "__main__":
    main()
