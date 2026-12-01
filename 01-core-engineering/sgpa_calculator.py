GRADE_POINTS = {
    "O": 10,
    "A+": 9,
    "A": 8,
    "B+": 7,
    "B": 6,
    "C": 5,
    "P": 4,
    "F": 0,
}


def calculate_sgpa(courses: list[tuple[str, int]]) -> float:
    total_credits = 0
    weighted_points = 0

    for subject, credits in courses:
        grade = input(f"Enter grade for {subject} ({credits} credits) [O/A+/A/B+/B/C/P/F]: ").strip().upper()
        points = GRADE_POINTS.get(grade, 0)
        total_credits += credits
        weighted_points += points * credits

    return weighted_points / total_credits if total_credits else 0.0


if __name__ == "__main__":
    print("--- First-Year CSE SGPA Calculator ---")
    semester_courses = [
        ("Engineering Mathematics", 4),
        ("Python Programming", 4),
        ("Computer Organization & Architecture", 3),
        ("Basic Electrical & Electronics", 3),
        ("Web Development Lab", 2),
    ]
    sgpa = calculate_sgpa(semester_courses)
    print(f"\nEstimated SGPA: {sgpa:.2f} / 10.00")
