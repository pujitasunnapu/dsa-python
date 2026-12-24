
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = ROOT / "templates"

TOPICS = {
    1: "Arrays & Hashing",
    2: "Two Pointers",
    3: "Sliding Window",
    4: "Stack",
    5: "Binary Search",
    6: "Linked List",
    7: "Trees",
    8: "Tries",
    9: "Heap / Priority Queue",
    10: "Backtracking",
    11: "Graphs",
    12: "Advanced Graphs",
    13: "1-D Dynamic Programming",
    14: "2-D Dynamic Programming",
    15: "Greedy",
    16: "Intervals",
    17: "Math & Geometry",
    18: "Bit Manipulation",
}


def create_problem():
    print("\n--- New DSA Problem ---\n")

    problem_id = int(input("LeetCode problem ID: "))
    name = input("Problem name: ").strip()

    if problem_id <= 0 or not name:
        print("Invalid problem ID or name.")
        return

    slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    problem_url = f"https://leetcode.com/problems/{slug}/"

    print("\nDifficulty:")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")

    difficulties = {1: "Easy", 2: "Medium", 3: "Hard"}
    difficulty = difficulties[int(input("Select difficulty: "))]

    print("\nTopics:")
    for number, topic in TOPICS.items():
        print(f"{number:02d}. {topic}")

    topic_number = int(input("\nSelect topic: "))
    topic = TOPICS[topic_number]

    pattern = input("Pattern (optional): ").strip()

    print("\nProblem Sheets:")
    print("1. NeetCode 150")
    print("2. LeetCode Top Interview 150")
    print("3. Both")
    print("4. Additional Problem")

    sheets = {
        1: "NeetCode 150",
        2: "LeetCode Top Interview 150",
        3: "NeetCode 150, LeetCode Top Interview 150",
        4: "Additional Problem",
    }

    sheet = sheets[int(input("Select sheet: "))]

    # Prevent duplicate problems across topics.
    existing = [
        path
        for path in ROOT.glob(f"[0-9][0-9]-*/{problem_id:04d}-*")
        if path.is_dir()
    ]

    if existing:
        print(f"\nProblem already exists: {existing[0]}")
        return

    topic_folder = next(
        path for path in ROOT.glob(f"{topic_number:02d}-*")
        if path.is_dir()
    )

    problem_folder = topic_folder / f"{problem_id:04d}-{slug}"

    # Read and populate templates.
    solution = (TEMPLATES / "solution.py").read_text(encoding="utf-8")
    readme = (TEMPLATES / "README.md").read_text(encoding="utf-8")

    replacements = {
        "[ID]": str(problem_id),
        "[Problem Name]": name,
        "[Difficulty]": difficulty,
        "[Topic]": topic,
    }

    for placeholder, value in replacements.items():
        solution = solution.replace(placeholder, value)
        readme = readme.replace(placeholder, value)

    readme = readme.replace("**Difficulty:**", f"**Difficulty:** {difficulty}")
    readme = readme.replace("**Topic:**", f"**Topic:** {topic}")
    readme = readme.replace("**Pattern:**", f"**Pattern:** {pattern}")
    readme = readme.replace("**Sheets:**", f"**Sheets:** {sheet}")
    readme = readme.replace("(URL)", f"({problem_url})")

    problem_folder.mkdir()

    (problem_folder / "solution.py").write_text(
        solution, encoding="utf-8"
    )
    (problem_folder / "README.md").write_text(
        readme, encoding="utf-8"
    )

    print("\nProblem created successfully!")
    print(f"Location: {problem_folder.relative_to(ROOT)}")


if __name__ == "__main__":
    try:
        create_problem()
    except (ValueError, KeyError, StopIteration) as error:
        print(f"Invalid input or missing topic folder: {error}")
    except OSError as error:
        print(f"File error: {error}")
