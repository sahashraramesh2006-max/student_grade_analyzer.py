
def calculate_grade(avg):
    if avg >= 90:
        return "A+"
    elif avg >= 80:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 50:
        return "D"
    else:
        return "F"


print("STUDENT GRADE ANALYZER")

name = input("Enter student name: ")

subjects = ["Python", "Java", "C++", "Maths", "English"]
marks = []

for subject in subjects:
    while True:
        try:
            mark = float(input(f"Enter {subject} marks: "))
            if 0 <= mark <= 100:
                marks.append(mark)
                break
            print("Enter marks between 0 and 100.")
        except ValueError:
            print("Enter a valid number.")

total = sum(marks)
average = total / len(subjects)
grade = calculate_grade(average)

if all(mark >= 35 for mark in marks):
    result = "PASS"
else:
    result = "FAIL"

print("\n----- PERFORMANCE REPORT -----")
print("Student:", name)
print("Total:", total, "/ 500")
print("Average:", round(average, 2), "%")
print("Grade:", grade)
print("Result:", result)
print("------------------------------")
