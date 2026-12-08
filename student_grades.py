students = {}

while True:
    name = input("student name (or done): ")
    if name == "done":
        break
    try:
        grade = float(input("grade: "))
    except ValueError:
        print("Please enter a number")
        continue
    students[name] = grade

if len(students) == 0:
    print("No students entered")
else:
    print("---- report ----")
    for name, grade in students.items():
        if grade >= 90:
            letter = "A"
        elif grade >= 80:
            letter = "B"
        elif grade >= 70:
            letter = "C"
        else:
            letter = "F"
        print(name, grade, letter)

    average = sum(students.values()) / len(students)
    print("Average:", round(average, 2))
    print("Highest:", max(students.values()))
    print("Lowest:", min(students.values()))
