# Student Grades Manager

A simple Python console program that stores student grades, assigns a letter grade to each student, and prints a report with the average, highest, and lowest grades.

## Features

- Add students with their name and grade
- Type `done` to finish and print the report
- Automatic letter grade for each student (A, B, C, or F)
- Calculates the average, highest, and lowest grades
- Handles invalid grade input and empty student list

## Grading scale

| Grade | Letter |
|-------|--------|
| 90 and above | A |
| 80 to 89 | B |
| 70 to 79 | C |
| Below 70 | F |

## How to run

Make sure Python is installed, then run:

```
python student_grades.py
```

## Example

```
student name (or done): fayza
grade:97
student name (or done): kareem
grade:86
student name (or done): omar
grade:60
student name (or done): done
---- report ----
fayza 97.0 A
kareem 86.0 B
omar 60.0 F
Average: 81.0
Highest: 97.0
Lowest: 60.0
```
## Error handling example

```
student name (or done): kareem
grade: abc
Please enter a number
```
## Concepts used

- Dictionaries
- `while` loops
- `if / elif / else`
- `sum()`, `max()`, `min()`, `round()`
- `try / except` for error handling
- `continue` to skip invalid input
