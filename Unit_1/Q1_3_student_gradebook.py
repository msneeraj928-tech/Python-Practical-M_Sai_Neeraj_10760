# Name: M.Sai Neeraj
# Roll Number: RU-25-10760
# Unit: 1 - Python Fundamentals, Strings & Tuples
# Question Number: 1.3 - Immutable Student Gradebook Analytics

SUBJECTS = ("Maths", "Physics", "Chemistry", "English")
MAX_MARK = 100
PASS_MARK = 40

# Nested tuple of tuples: (roll_no, name, (m1, m2, m3, m4))
SAMPLE_STUDENTS = (
    (101, "Aarav Sharma", (88, 92, 79, 85)),
    (102, "Diya Verma", (95, 90, 93, 97)),
    (103, "Kabir Singh", (45, 38, 52, 60)),
    (104, "Meera Nair", (72, 68, 75, 80)),
    (105, "Rohan Das", (30, 42, 35, 48)),
    (106, "Sneha Patel", (81, 77, 69, 74)),
)


def read_int(prompt, minimum, maximum=None):
    """Read an integer with validation."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("  Please enter a whole number.")
            continue
        if value < minimum or (maximum is not None and value > maximum):
            limit = f"{minimum}-{maximum}" if maximum is not None else f">= {minimum}"
            print(f"  Value must be in range {limit}.")
            continue
        return value


def collect_students():
    """Build the nested tuple from user input (tuple packing)."""
    n = read_int("How many students? ", 1)
    students = ()
    for i in range(1, n + 1):
        print(f"\n-- Student {i} --")
        roll_no = read_int("  Roll no : ", 1)
        name = input("  Name    : ").strip() or f"Student{i}"
        marks = ()
        for subject in SUBJECTS:
            marks += (read_int(f"  {subject} (0-{MAX_MARK}): ", 0, MAX_MARK),)
        students += ((roll_no, name, marks),)
    return students


def grade_for(percentage):
    if percentage >= 90:
        return "A"
    if percentage >= 75:
        return "B"
    if percentage >= 60:
        return "C"
    if percentage >= PASS_MARK:
        return "D"
    return "F"


def analyse(students):
    """Return a tuple of (roll, name, marks, total, percentage, grade)."""
    results = []
    for roll_no, name, (m1, m2, m3, m4) in students:  # tuple unpacking
        total = m1 + m2 + m3 + m4
        percentage = total / (len(SUBJECTS) * MAX_MARK) * 100
        results.append((roll_no, name, (m1, m2, m3, m4), total, percentage, grade_for(percentage)))
    return tuple(results)


def print_report(results):
    header = f"{'Roll':<6}{'Name':<16}" + "".join(f"{s:>11}" for s in SUBJECTS)
    header += f"{'Total':>7}{'Perc %':>9}{'Grade':>7}"
    print("\n" + header)
    print("-" * len(header))
    for roll_no, name, marks, total, pct, grade in results:
        row = f"{roll_no:<6}{name:<16}" + "".join(f"{m:>11}" for m in marks)
        row += f"{total:>7}{pct:>9.2f}{grade:>7}"
        print(row)

    # Class topper and lowest scorer (index 4 = percentage)
    topper = max(results, key=lambda r: r[4])
    lowest = min(results, key=lambda r: r[4])
    print(f"\nClass topper   : {topper[1]} ({topper[4]:.2f}%, grade {topper[5]})")
    print(f"Lowest scorer  : {lowest[1]} ({lowest[4]:.2f}%, grade {lowest[5]})")

    # Subject-wise averages
    print("\nSubject-wise averages:")
    for idx, subject in enumerate(SUBJECTS):
        average = sum(r[2][idx] for r in results) / len(results)
        print(f"  {subject:<10}: {average:6.2f}")

    # Students passing every subject
    passed_all = sum(1 for r in results if all(m >= PASS_MARK for m in r[2]))
    print(f"\nStudents passing all subjects (>= {PASS_MARK} in each): {passed_all} of {len(results)}")

    # Ranked tuple of names sorted by percentage
    ranked = tuple(r[1] for r in sorted(results, key=lambda r: r[4], reverse=True))
    print("\nRanked list (tuple of names):")
    print(ranked)
    for rank, name in enumerate(ranked, start=1):
        print(f"  {rank}. {name}")


def main():
    print("=== Immutable Student Gradebook Analytics ===")
    use_sample = input("Use built-in sample data? (y/n): ").strip().lower() == "y"
    students = SAMPLE_STUDENTS if use_sample else collect_students()
    print_report(analyse(students))


if __name__ == "__main__":
    main()
