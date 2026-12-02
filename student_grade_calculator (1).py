"""Student Grade Calculator - single file version."""

# ASSUMPTIONS (not stated in the proposal): change these to match your requirements.
PASSING_GRADE = 75
MIN_GRADE = 0
MAX_GRADE = 100


def get_positive_int(prompt):
    """Keep asking until the user enters a whole number greater than 0."""
    while True:
        try:
            value = int(input(prompt))
            if value <= 0:
                print("Please enter a number greater than 0.")
            else:
                return value
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def get_grades(number_of_subjects):
    """Use a loop to collect one grade per subject and store them in a list."""
    grades = []
    for i in range(1, number_of_subjects + 1):
        while True:
            try:
                grade = float(input(f"Enter grade for subject {i}: "))
                if grade < MIN_GRADE or grade > MAX_GRADE:
                    print(f"Grade must be between {MIN_GRADE} and {MAX_GRADE}.")
                else:
                    grades.append(grade)
                    break
            except ValueError:
                print("Invalid input. Please enter a number.")
    return grades


def calculate_total_and_average(grades):
    """Add all grades, then divide by the number of subjects."""
    total = 0
    for grade in grades:
        total += grade
    average = total / len(grades)
    return total, average  # returned as a tuple


def get_result(average):
    """Return 'Passed' or 'Failed' based on the average grade."""
    if average >= PASSING_GRADE:
        return "Passed"
    else:
        return "Failed"


def display_report(report):
    """Print the student's name, grades, total, average, and final result."""
    print("\n----- STUDENT GRADE REPORT -----")
    print(f"Student Name : {report['name']}")
    print(f"Grades       : {report['grades']}")
    print(f"Total Grades : {report['total']:.2f}")
    print(f"Average Grade: {report['average']:.2f}")
    print(f"Final Result : {report['result']}")
    print("--------------------------------")


def main():
    print("=== Student Grade Calculator ===")

    # Inputs: student's name, number of subjects, grades for each subject
    name = input("Enter student's name: ").strip()
    while name == "":
        name = input("Name cannot be empty. Enter student's name: ").strip()

    number_of_subjects = get_positive_int("Enter number of subjects: ")
    grades = get_grades(number_of_subjects)

    # Processing: total, average, and pass/fail result
    total, average = calculate_total_and_average(grades)
    result = get_result(average)

    # Outputs
    report = {
        "name": name,
        "grades": grades,
        "total": total,
        "average": average,
        "result": result,
    }
    display_report(report)


if __name__ == "__main__":
    main()
