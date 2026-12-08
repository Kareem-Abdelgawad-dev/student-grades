students = {}
while True:
    name = input("student name (or done): ")
    if name == "done":
        break
    grade = float(input("grade:"))
    students[name] = grade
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



