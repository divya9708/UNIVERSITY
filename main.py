
MIN_AGGREGATE = 75
MIN_SUBJECT_MARK = 60
MIN_ATTENDANCE = 75
MAX_INCOME = 250000


def check_eligibility(student):
    if student["aggregate"] < MIN_AGGREGATE:
        return False

    for mark in student["subjects"]:
        if mark < MIN_SUBJECT_MARK:
            return False

    if student["attendance"] < MIN_ATTENDANCE:
        return False

    if student["income"] > MAX_INCOME:
        return False

    return True


def main():
    students = []
    eligible = []

    n = int(input("Enter number of applicants: "))

    for i in range(n):
        print("\nEnter details of student", i + 1)

        name = input("Student name: ")
        roll = input("Roll number: ")

        aggregate = float(input("Aggregate percentage: "))

        subject_count = int(input("Number of subjects: "))
        subjects = []

        for j in range(subject_count):
            mark = float(input("Enter subject mark: "))
            subjects.append(mark)

        attendance = float(input("Attendance percentage: "))
        income = float(input("Annual family income: "))

        student = {
            "name": name,
            "roll": roll,
            "aggregate": aggregate,
            "subjects": subjects,
            "subject_total": sum(subjects),
            "attendance": attendance,
            "income": income
        }

        students.append(student)

        if check_eligibility(student):
            eligible.append(student)

    # Rank eligible students
    eligible.sort(
        key=lambda s: (
            -s["aggregate"],
            -s["subject_total"],
            -s["attendance"],
            s["income"],
            s["roll"]
        )
    )

    print("\n===== SCHOLARSHIP MERIT LIST =====")

    if len(eligible) == 0:
        print("No eligible students found.")

    else:
        for i in range(len(eligible)):
            s = eligible[i]

            print("\nRank:", i + 1)
            print("Name:", s["name"])
            print("Roll Number:", s["roll"])
            print("Aggregate:", s["aggregate"])
            print("Attendance:", s["attendance"])
            print("Annual Income:", s["income"])

    print("\nTotal Applicants:", n)
    print("Eligible Students:", len(eligible))
    print("Ineligible Students:", n - len(eligible))


if __name__ == "__main__":
    main()
