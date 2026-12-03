from pathlib import Path


DATA = Path(__file__).resolve().parent / "data"


def load_assignments():
    lines = (DATA / "assignments.txt").read_text(encoding="utf-8").splitlines()
    return {
        name.casefold(): (assignment_id, int(points))
        for name, assignment_id, points in zip(lines[::3], lines[1::3], lines[2::3])
    }


def load_submissions():
    for file in (DATA / "submissions").glob("*.txt"):
        student_id, assignment_id, score = file.read_text(encoding="utf-8").strip().split("|")
        yield student_id, assignment_id, int(score)


def main():
    print("1. Student grade")
    print("2. Assignment statistics")
    print("3. Assignment graph")
    print()
    selection = input("Enter your selection: ").strip()

    if selection == "1":
        name = input("What is the student's name: ").strip()
        lines = (DATA / "students.txt").read_text(encoding="utf-8").splitlines()
        students = {line[3:].strip(): line[:3] for line in lines if line.strip()}
        if name not in students:
            print("Student not found")
            return

        points_by_id = dict(load_assignments().values())
        weighted_score = sum(
            score * points_by_id[assignment_id]
            for student_id, assignment_id, score in load_submissions()
            if student_id == students[name]
        )
        print(f"{weighted_score / 1000:.0f}%")
        return

    name = input("What is the assignment name: ").strip()
    assignment_key = name.casefold()
    assignments = load_assignments()
    if assignment_key not in assignments:
        print("Assignment not found")
        return

    target_id, _ = assignments[assignment_key]
    scores = [
        score for _, assignment_id, score in load_submissions()
        if assignment_id == target_id
    ]

    if selection == "2":
        print(f"Min: {min(scores)}%")
        print(f"Avg: {sum(scores) // len(scores)}%")
        print(f"Max: {max(scores)}%")
    else:
        import matplotlib.pyplot as plt

        plt.hist(scores, bins=range(0, 101, 10), edgecolor="white")
        plt.title(f"{name} Score Distribution")
        plt.xlabel("Score (%)")
        plt.ylabel("Number of students")
        plt.tight_layout()
        plt.show()


if __name__ == "__main__":
    main()