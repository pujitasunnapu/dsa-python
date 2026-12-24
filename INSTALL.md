# DSA repository upgrade

For Pujita's existing dsa-python repository. Snapshot: 24 December 2026.

## Contents

- sheets/master_problems.csv — 223 unique LeetCode IDs. The two membership flags each have 150 Yes entries; 77 IDs are shared. Seven NeetCode entries are LeetCode Premium.
- sheets/neetcode-150.md and sheets/leetcode-top-interview-150.md — generated topic-wise indexes (150 entries each).
- scripts/new_problem.py — creates a problem using its ID and existing templates.
- scripts/update_progress.py — marks reviewed problems and rebuilds the indexes and root README progress section.
- INSTALL.md — these instructions.

Existing solution folders, templates, and the root README are not included in the upgrade.

## Install on Windows PowerShell

1. Extract dsa_upgrade.zip into Downloads using File Explorer.
2. Open VS Code in your existing repository and open PowerShell.
3. Verify you are in dsa-python and your working tree is clean using git status.
4. From the repository root, run:

~~~powershell
$upgrade = Join-Path $HOME "Downloads\dsa_upgrade"
Copy-Item "$upgrade\sheets\*" ".\sheets\" -Force
Copy-Item "$upgrade\scripts\new_problem.py" ".\scripts\new_problem.py" -Force
Copy-Item "$upgrade\scripts\update_progress.py" ".\scripts\update_progress.py" -Force
python scripts/update_progress.py
git status
git diff
~~~

If the archive was extracted elsewhere, change the $upgrade path to the actual extracted folder. The commands intentionally replace the previous new_problem.py and two sheet indexes. They leave existing problem folders and templates alone. The updater appends a marked section to the root README on its first run and thereafter replaces only that section.

Check changes before committing:

~~~powershell
git add sheets scripts README.md
git commit -m "chore: consolidate DSA sheets and automate progress"
git push origin main
~~~

## Daily workflow

List the available IDs for a topic:

~~~powershell
python scripts/new_problem.py --list-topic 1
~~~

Create a problem:

~~~powershell
python scripts/new_problem.py 1 --pattern "Hash Map"
~~~

The pattern argument is optional. Existing folders are detected by numeric ID even if the folder slug or topic differs from the canonical CSV path. The script never overwrites those files. If an extra problem is outside the two sheets, add its verified row to the CSV with both sheet flags No (it will not count in the two-sheet combined or individual progress). Use an official LeetCode slug and the correct topic folder.

After independently solving the problem, testing your implementation, submitting to LeetCode, completing your assessment and writing your README:

~~~powershell
python scripts/update_progress.py --mark-solved 1
git add .
git commit -m "solve: LC 0001 Two Sum"
git push
~~~

For the existing Contains Duplicate problem, only run this once you have actually added the reviewed implementation and notes:

~~~powershell
python scripts/update_progress.py --mark-solved 217
~~~

To undo a completion:

~~~powershell
python scripts/update_progress.py --mark-unsolved 217
~~~

To simply refresh indexes, run python scripts/update_progress.py. Add --no-root-readme to change only the sheet indexes.

## Completion rules

Completion is not inferred from a folder or file's existence. Both files must exist, solution.py must parse and contain a non-obvious-stub function or method, and the README must contain exactly one explicit **Status:** Solved line. The mark command sets this after checking the solution. The script does not run arbitrary solution code or certify correctness, LeetCode acceptance, or interview readiness. Never mark a problem solved merely because you generated its template. Existing solutions without the status marker are intentionally counted as in progress; duplicate folders are excluded until resolved.

## Sources and limitations

- Official NeetCode plan: https://neetcode.io/practice/practice/neetcode150 — topic counts and difficulty totals (28 Easy, 101 Medium, 21 Hard) matched.
- NeetCode's creator repository metadata: https://github.com/neetcode-gh/leetcode/blob/main/.problemSiteData.json — accessible portions checked.
- Full NeetCode ID/topic mirror: https://github.com/mdmzfzl/NeetCode-Solutions — corrected an erroneous ID/difficulty for Copy List with Random Pointer, moved Generate Parentheses to Backtracking according to the current official counts, and used current LeetCode difficulty for Edit Distance.
- Cross-check of all 150 NeetCode URL slugs: https://github.com/krmanik/Anki-NeetCode/blob/main/neetcode-150-list.json
- Official LeetCode plan: https://leetcode.com/studyplan/top-interview-150/ — all 150 titles and difficulty labels, plus IDs and URL slugs checked against direct official problem links.
- NeetCode-only LeetCode URLs: all 73 checked against official LeetCode pages; 66 public pages exposed and matched their ID/title/difficulty, while seven Premium entries were verified using the mirrored metadata.
- Additional community cross-check: https://leetcode.com/problem-list/wask04lv/

The NeetCode official plan's rendered question rows were not exposed by the web source; its complete membership was reconstructed from the mirrors and matched against the official topic/difficulty counts, rather than independently extracting every row from the official page. The topic assignments of LeetCode-only problems are pedagogical choices, not official NeetCode categories.
