# ============================================================
#  Assignment  : Student Data Manager
#  Date        : 19/02/2026
#  Description : Store data for 5 students using dictionaries,
#                print topper, class average, and assign grades
# ============================================================


# ── Student Database (list of dictionaries) ──────────────────

students = [
    {
        "id"      : "S001",
        "name"    : "Aarav Sharma",
        "age"     : 17,
        "subjects": {
            "Mathematics" : 92,
            "Science"     : 88,
            "English"     : 76,
            "History"     : 81,
            "Computer"    : 95,
        }
    },
    {
        "id"      : "S002",
        "name"    : "Priya Nair",
        "age"     : 16,
        "subjects": {
            "Mathematics" : 78,
            "Science"     : 91,
            "English"     : 85,
            "History"     : 73,
            "Computer"    : 89,
        }
    },
    {
        "id"      : "S003",
        "name"    : "Rohan Mehta",
        "age"     : 17,
        "subjects": {
            "Mathematics" : 55,
            "Science"     : 62,
            "English"     : 70,
            "History"     : 58,
            "Computer"    : 67,
        }
    },
    {
        "id"      : "S004",
        "name"    : "Sneha Iyer",
        "age"     : 16,
        "subjects": {
            "Mathematics" : 98,
            "Science"     : 94,
            "English"     : 90,
            "History"     : 96,
            "Computer"    : 99,
        }
    },
    {
        "id"      : "S005",
        "name"    : "Karan Patel",
        "age"     : 17,
        "subjects": {
            "Mathematics" : 40,
            "Science"     : 53,
            "English"     : 61,
            "History"     : 47,
            "Computer"    : 55,
        }
    },
]


# ── Helper Functions ─────────────────────────────────────────

def banner(text):
    print("\n" + "=" * 60)
    print(f"  {text}")
    print("=" * 60)

def section(text):
    print(f"\n  ── {text}")
    print(f"  {'─' * 52}")

def calculate_average(subjects: dict) -> float:
    """Return the average marks across all subjects."""
    return sum(subjects.values()) / len(subjects)

def calculate_total(subjects: dict) -> int:
    """Return the total marks across all subjects."""
    return sum(subjects.values())

def assign_grade(average: float) -> tuple:
    """
    Return a (grade, remark) tuple based on average marks.
    Grading scale:
        90–100 → A+  Outstanding
        80–89  → A   Excellent
        70–79  → B   Good
        60–69  → C   Average
        50–59  → D   Below Average
        < 50   → F   Fail
    """
    if average >= 90:
        return "A+", "Outstanding"
    elif average >= 80:
        return "A",  "Excellent"
    elif average >= 70:
        return "B",  "Good"
    elif average >= 60:
        return "C",  "Average"
    elif average >= 50:
        return "D",  "Below Average"
    else:
        return "F",  "Fail"

def enrich_students(students: list) -> list:
    """Add total, average, grade, and remark to every student dict."""
    for s in students:
        s["total"]   = calculate_total(s["subjects"])
        s["average"] = round(calculate_average(s["subjects"]), 2)
        s["grade"], s["remark"] = assign_grade(s["average"])
    return students


# ── Display Functions ────────────────────────────────────────

def display_all_students(students: list):
    section("All Student Records")
    for s in students:
        print(f"\n  ┌─ {s['id']}  {s['name']}  (Age: {s['age']})")
        for subject, marks in s["subjects"].items():
            bar = "▓" * (marks // 10) + "░" * (10 - marks // 10)
            print(f"  │   {subject:<14}: {marks:>3}  {bar}")
        print(f"  │")
        print(f"  │   Total   : {s['total']} / {len(s['subjects']) * 100}")
        print(f"  │   Average : {s['average']}")
        print(f"  └─  Grade   : {s['grade']}  ({s['remark']})")

def display_grade_report(students: list):
    section("Grade Report Card")
    max_name = max(len(s["name"]) for s in students)
    header = f"  {'ID':<6} {'Name':<{max_name+2}} {'Total':>7} {'Avg':>7} {'Grade':>6} {'Remark'}"
    print(f"\n{header}")
    print(f"  {'─'*6} {'─'*(max_name+2)} {'─'*7} {'─'*7} {'─'*6} {'─'*15}")
    for s in students:
        print(f"  {s['id']:<6} {s['name']:<{max_name+2}} "
              f"{s['total']:>7} {s['average']:>7.2f} {s['grade']:>6}   {s['remark']}")

def display_topper(students: list):
    section("Class Topper 🏆")
    topper = max(students, key=lambda s: s["average"])
    print(f"""
  Name    : {topper['name']}
  ID      : {topper['id']}
  Total   : {topper['total']} / {len(topper['subjects']) * 100}
  Average : {topper['average']}
  Grade   : {topper['grade']}  ({topper['remark']})

  Subject-wise marks:""")
    for subject, marks in topper["subjects"].items():
        print(f"    {subject:<14}: {marks}")

def display_class_average(students: list):
    section("Class Statistics 📊")
    all_avgs    = [s["average"] for s in students]
    class_avg   = round(sum(all_avgs) / len(all_avgs), 2)
    highest_avg = max(all_avgs)
    lowest_avg  = min(all_avgs)

    above_avg   = [s["name"] for s in students if s["average"] >= class_avg]
    below_avg   = [s["name"] for s in students if s["average"] <  class_avg]

    print(f"""
  Class Average   : {class_avg}
  Highest Average : {highest_avg}  ({next(s['name'] for s in students if s['average'] == highest_avg)})
  Lowest Average  : {lowest_avg}  ({next(s['name'] for s in students if s['average'] == lowest_avg)})

  Above class average : {', '.join(above_avg)}
  Below class average : {', '.join(below_avg)}""")

    # Grade distribution
    print(f"\n  Grade Distribution:")
    grade_counts = {}
    for s in students:
        grade_counts[s["grade"]] = grade_counts.get(s["grade"], 0) + 1
    for grade in ["A+", "A", "B", "C", "D", "F"]:
        count = grade_counts.get(grade, 0)
        bar   = "█" * count
        print(f"    {grade:>3}  {bar:<10} {count} student(s)")

def display_subject_toppers(students: list):
    section("Subject-wise Toppers 🎯")
    subjects = list(students[0]["subjects"].keys())
    print()
    for subject in subjects:
        topper = max(students, key=lambda s: s["subjects"][subject])
        score  = topper["subjects"][subject]
        print(f"  {subject:<14}: {topper['name']:<20}  ({score}/100)")


# ── Main ─────────────────────────────────────────────────────

def main():
    banner("Student Data Manager  📚")
    print(f"\n  Total students  : {len(students)}")
    print(f"  Subjects tracked: {len(students[0]['subjects'])}")
    print(f"  Max total marks : {len(students[0]['subjects']) * 100}")

    # Enrich all student dicts with computed fields
    enrich_students(students)

    # Display sections
    display_all_students(students)
    display_grade_report(students)
    display_topper(students)
    display_class_average(students)
    display_subject_toppers(students)

    banner("Report Complete ✅")
    print("""
  Summary:
    • 5 student records stored using dictionaries
    • Grades assigned using if/elif/else ladder
    • Topper identified using max() with a lambda key
    • Class average computed from all student averages
    • Subject-wise and grade distribution analysis done
""")


if __name__ == "__main__":
    main()
