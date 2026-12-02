# CS 26 Exam 2 – Technical Documentation

## Student Grade Calculator

**Student:** Sobrecarey, Ron  
**Course coverage:** Weeks 4–5 Python concepts  
**Program type:** Console-based grade calculator  
**Program file:** `student_grade_calculator.py`

---

## A. Program Title and Overview

The Student Grade Calculator is a simple Python console program made for students and teachers. Its main purpose is to calculate a student's average grade based on the scores they got in different subjects.

The user enters a student's name, the number of subjects, and the grade for each subject. The program stores the grades in a list, uses loops to collect and add them, then computes the average and displays whether the student **Passed** or **Failed**.

## B. Problem Description

Calculating grades by hand can take a lot of time, especially when teachers or students are busy. It is also easy to make mistakes when adding many grades and computing the average. The Student Grade Calculator solves this by doing the calculation automatically. Instead of computing everything manually, the user only enters the grades and the program gives the result.

### Inputs
- Student's name
- Number of subjects
- Grade for each subject

### Processing
- Store the entered grades in a list
- Use a loop to accept the grades from the user
- Add all the grades together
- Divide the total by the number of subjects to get the average
- Use an `if`/`else` statement to check if the student passed or failed

### Outputs
- Student's name
- List of entered grades
- Total of the grades
- Average grade
- Final result (Passed or Failed)

## C. Program Objectives

1. Allow the user to enter a student's name and grades for multiple subjects.
2. Store the entered grades using a Python list.
3. Use loops to collect and process multiple grades.
4. Automatically calculate the student's average grade.
5. Determine and display whether the student passed or failed based on the average grade.

## D. Program Requirements and Features

**Features already implemented:**
- Asks for the student's name and does not accept an empty name.
- Asks for the number of subjects and only accepts a whole number greater than 0.
- Collects one grade per subject using a loop and stores them in a list.
- Rejects grades that are not numbers or are outside the allowed range.
- Computes the total and average of the grades.
- Displays a report with the name, grades, total, average, and final result.

**Assumptions used in the code:**
The proposal did not state the passing grade or the valid grade range, so the program uses these constants:

```python
PASSING_GRADE = 75
MIN_GRADE = 0
MAX_GRADE = 100
```

A student passes if the average is **75 or higher**, and each grade must be from **0 to 100**. These values can be changed at the top of the file if the teacher uses a different standard.

**Limitations:**
- The program handles only one student per run.
- Grades are not saved to a file, so the results are lost when the program closes (see Section H).
- The program is a single file and does not use separate modules (see Section E).
- All subjects count equally. There are no weights or units.
- It does not use subject names, only "subject 1", "subject 2", and so on.

**Planned enhancements:** none are part of the current proposal. Possible improvements are listed in the Conclusion.

## E. Program Structure and Modules

```text
student_grade_calculator/
└── student_grade_calculator.py
```

The program is written as a **single-file program**, so there is only one `.py` file and no custom module is imported. It also does not import any standard-library modules. Everything it needs (`input`, `print`, `int`, `float`, `range`, `len`) is built into Python.

Even though it is one file, the code is divided into separate functions so each part has one job:

| Part of the file | What it does |
|---|---|
| Constants at the top | Store the passing grade and the minimum and maximum grade |
| `get_positive_int()` | Asks for the number of subjects |
| `get_grades()` | Collects the grades using a loop and returns a list |
| `calculate_total_and_average()` | Computes the total and average |
| `get_result()` | Decides Passed or Failed |
| `display_report()` | Prints the final report |
| `main()` | Runs the steps in order |

The line below makes sure `main()` runs only when the file is executed directly:

```python
if __name__ == "__main__":
    main()
```

## F. Data Structures

### List
A list stores the grades because the number of subjects is not fixed. Each grade is added with `append()` as the user enters it.

```python
grades = []
...
grades.append(grade)
```

A list fits this data because it can grow to any size and keeps the grades in the order they were entered.

### Tuple
`calculate_total_and_average()` returns two values at once, the total and the average. Python packs them into a tuple.

```python
return total, average  # returned as a tuple
```

The tuple is unpacked in `main()`:

```python
total, average = calculate_total_and_average(grades)
```

A tuple fits here because the function returns exactly two related values that should not change after they are returned.

### Dictionary
The final report is stored in a dictionary so each value has a clear name (key).

```python
report = {
    "name": name,
    "grades": grades,
    "total": total,
    "average": average,
    "result": result,
}
```

A dictionary is better than a plain list here because `report["average"]` is easier to understand than remembering that the average is at position 3. It also lets all the report data be passed to `display_report()` as one argument.

## G. Functions

| Function | Parameters | Returns | Purpose |
|---|---|---|---|
| `get_positive_int` | `prompt` | `int` | Keeps asking until the user enters a whole number greater than 0 |
| `get_grades` | `number_of_subjects` | `list` of `float` | Collects one valid grade per subject and stores them in a list |
| `calculate_total_and_average` | `grades` | `tuple` `(total, average)` | Adds all the grades and divides by the number of grades |
| `get_result` | `average` | `str` (`"Passed"` or `"Failed"`) | Compares the average with `PASSING_GRADE` |
| `display_report` | `report` | `None` | Prints the student report |
| `main` | none | `None` | Collects inputs, calls the other functions, and shows the output |

**Example 1: total and average**

```python
def calculate_total_and_average(grades):
    total = 0
    for grade in grades:
        total += grade
    average = total / len(grades)
    return total, average
```

The `for` loop goes through each grade in the list and adds it to `total`. After the loop, the total is divided by the number of grades (`len(grades)`) to get the average. Both values are returned together as a tuple. Division by zero cannot happen because `get_positive_int()` makes sure there is at least one subject.

**Example 2: pass or fail**

```python
def get_result(average):
    if average >= PASSING_GRADE:
        return "Passed"
    else:
        return "Failed"
```

This function uses an `if`/`else` statement. If the average is equal to or higher than `PASSING_GRADE` (75), it returns `"Passed"`. Otherwise it returns `"Failed"`.

## H. File Handling

The current program **does not use file handling**. It does not open, read, or write any file, so there are no file names, file modes (`r`, `w`, `a`), or `with open(...)` statements in the code.

- **Absent or malformed files:** not applicable, since the program does not read any file.
- **Persistence:** records **do not persist** between runs. All data is stored in memory (the `grades` list and `report` dictionary) and disappears when the program ends. The report is only shown on the screen.

File handling was not included in the proposal, so I did not add it. A possible improvement is to save each report to a text file (see the Conclusion).

## I. Error Handling

The program expects mistakes from the user when typing the inputs. It handles them with `try`/`except ValueError` inside loops, so the question is asked again until the user gives a valid answer.

```python
def get_positive_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value <= 0:
                print("Please enter a number greater than 0.")
            else:
                return value
        except ValueError:
            print("Invalid input. Please enter a whole number.")
```

```python
try:
    grade = float(input(f"Enter grade for subject {i}: "))
    if grade < MIN_GRADE or grade > MAX_GRADE:
        print(f"Grade must be between {MIN_GRADE} and {MAX_GRADE}.")
    else:
        grades.append(grade)
        break
except ValueError:
    print("Invalid input. Please enter a number.")
```

**Input-validation errors handled by the program:**
- Text instead of a number for the number of subjects or a grade (`ValueError` from `int()` or `float()`)
- Number of subjects that is 0 or negative (checked with an `if` statement)
- Grade below 0 or above 100 (checked with an `if` statement)
- Empty student name (checked with a `while` loop in `main()`)

**Unexpected programming errors:** The program only catches `ValueError`. It does not use a bare `except:`, so other errors (for example, pressing Ctrl+C or a bug in the code) are not hidden. The program also has no handling for end-of-input (`EOFError`).

## J. Testing, Debugging, and Results

I tested the program by running `student_grade_calculator.py` and typing the inputs below. The actual results are what the program displayed.

| Test ID | Scenario | Input | Expected result | Actual result | Status |
|---|---|---|---|---|---|
| T01 | Normal case (passing) | Name: Ana, subjects: 3, grades: 90, 85, 80 | Total 255.00, average 85.00, Passed | Total 255.00, average 85.00, Passed | Pass |
| T02 | Normal case (failing) | Name: Ben, subjects: 3, grades: 60, 70, 65 | Total 195.00, average 65.00, Failed | Total 195.00, average 65.00, Failed | Pass |
| T03 | Boundary: average exactly 75 | Name: Cara, subjects: 2, grades: 75, 75 | Average 75.00, Passed | Average 75.00, Passed | Pass |
| T04 | Boundary: lowest and highest grade | Name: Dan, subjects: 2, grades: 0, 100 | Both accepted, average 50.00, Failed | Both accepted, average 50.00, Failed | Pass |
| T05 | Boundary: just below passing | Name: Kim, subjects: 1, grade: 74.99 | Failed | Average 74.99, Failed | Pass |
| T06 | Invalid: grade above 100 | Subjects: 1, grade: 101, then 90 | Error message, then asks again | "Grade must be between 0 and 100." then accepted 90 | Pass |
| T07 | Invalid: negative grade | Subjects: 1, grade: -5, then 70 | Error message, then asks again | "Grade must be between 0 and 100." then accepted 70 | Pass |
| T08 | Invalid: letters as grade | Subjects: 1, grade: abc, then 88 | Error message, then asks again | "Invalid input. Please enter a number." then accepted 88 | Pass |
| T09 | Invalid: number of subjects | Subjects: 0, then abc, then 2 | Error messages, then accepts 2 | "Please enter a number greater than 0.", then "Invalid input. Please enter a whole number.", then accepted 2 | Pass |
| T10 | Invalid: empty name | Name: (empty), then Gus | Error message, then asks again | "Name cannot be empty. Enter student's name:" then accepted Gus | Pass |
| T11 | Decimal grades | Name: Lee, subjects: 2, grades: 88.5, 91.25 | Total 179.75, average about 89.88, Passed | Total 179.75, average 89.88, Passed | Pass |
| T12 | Invalid: `nan` as grade | Subjects: 1, grade: nan | Rejected as invalid | Accepted. Grades: `[nan]`, total nan, average nan, Failed | **Fail** |

### Debugging observation

**Defect observed (test T12):** When I typed `nan` as a grade, the program accepted it and showed `nan` for the total and average, then reported "Failed".

**Why it happens:** Python's `float()` accepts the text `"nan"` (meaning "not a number"). Any comparison with `nan` is `False`, so `grade < MIN_GRADE or grade > MAX_GRADE` is also `False`, and the grade is not rejected by the range check.

**Correction (proposed, not yet applied to the submitted code):** Change the range check so it only accepts grades that are *confirmed* to be inside the range:

```python
if not (MIN_GRADE <= grade <= MAX_GRADE):
    print(f"Grade must be between {MIN_GRADE} and {MAX_GRADE}.")
else:
    grades.append(grade)
    break
```

With this version, a `nan` grade fails the check and the user is asked again.

**How to verify the correction:** After applying the change, run the program again with the input from T12 (grade `nan`) and confirm that it shows the "Grade must be between 0 and 100." message. Also repeat T01, T06, and T07 to make sure the normal and invalid cases still behave as before.

> Note: Tests T01–T12 were run on the program exactly as submitted, without the proposed fix. This defect is unlikely in normal use, but it shows a limitation of the current validation.

## K. Conclusion

The Student Grade Calculator accomplishes its objectives. It accepts a student's name and grades, stores the grades in a list, uses loops to collect and add them, computes the average automatically, and shows whether the student passed or failed. It also demonstrates the use of a list, a tuple (the returned total and average), a dictionary (the report), functions, and `try`/`except` error handling.

**Limitations:** it handles only one student per run, does not save results to a file, uses a single file without separate modules, and still accepts `nan` as a grade (test T12).

**Possible improvements:**
1. Apply the fix for the `nan` problem and save the report of each student to a text file using `with open(...)`, so records are kept after the program closes.
2. Allow the user to enter subject names and to process several students in one run.

## L. References

- Python Software Foundation. *Python 3 documentation*. https://docs.python.org/3/
- CS 26 course materials and Exam 2 instructions.
- Add any other sources or assistance you actually used, following your school's academic-integrity policy.
