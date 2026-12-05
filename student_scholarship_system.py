"""
Student Scholarship Eligibility System
Author: Maria7-devloper
"""

def get_percentage(prompt):
    """Read and validate a percentage between 0 and 100."""
    while True:
        try:
            value = float(input(prompt))
            if 0 <= value <= 100:
                return value
            print("Invalid input: enter a value from 0 to 100.")
        except ValueError:
            print("Invalid input: please enter a valid number.")


def get_income(prompt):
    """Read and validate a non-negative monthly income."""
    while True:
        try:
            value = float(input(prompt))
            if value >= 0:
                return value
            print("Invalid input: income cannot be negative.")
        except ValueError:
            print("Invalid input: please enter a valid number.")


def main():
    print("=" * 52)
    print("       STUDENT SCHOLARSHIP ELIGIBILITY SYSTEM")
    print("=" * 52)

    # Keep asking until a non-empty student name is entered.
    while True:
        student_name = input("Enter student's name: ").strip()
        if student_name:
            break
        print("Name cannot be empty. Please try again.")

    marks = get_percentage("Enter marks percentage: ")
    attendance = get_percentage("Enter attendance percentage: ")
    monthly_income = get_income("Enter monthly family income (Rs.): ")

    reasons = []

    # Check every eligibility condition so all failure reasons are reported.
    if marks < 80:
        reasons.append("Marks are below the required 80%.")
    if attendance < 85:
        reasons.append("Attendance is below the required 85%.")
    if monthly_income > 50000:
        reasons.append("Monthly family income is above Rs. 50,000.")

    print("\n" + "=" * 52)
    print("             SCHOLARSHIP EVALUATION REPORT")
    print("=" * 52)
    print(f"Student Name          : {student_name}")
    print(f"Marks                 : {marks:.2f}%")
    print(f"Attendance            : {attendance:.2f}%")
    print(f"Monthly Family Income : Rs. {monthly_income:,.2f}")

    if not reasons:
        print("Eligibility Status    : ELIGIBLE")
        if marks >= 90:
            scholarship_type = "Full Scholarship"
        else:
            scholarship_type = "Partial Scholarship"
        print(f"Scholarship Award     : {scholarship_type}")
    else:
        print("Eligibility Status    : NOT ELIGIBLE")
        print("Scholarship Award     : None")
        print("Reason(s):")
        for reason in reasons:
            print(f"- {reason}")

    print("=" * 52)


if __name__ == "__main__":
    main()
