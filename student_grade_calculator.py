# Student Grade Calculator

print("Student Grade Calculator")

marks = []

for i in range(1, 6):
    mark = float(input(f"Enter marks of Subject {i}: "))
    marks.append(mark)

average = sum(marks) / len(marks)

if average >= 90:
    grade = "A+"
elif average >= 80:
    grade = "A"
elif average >= 70:
    grade = "B"
elif average >= 60:
    grade = "C"
elif average >= 50:
    grade = "D"
else:
    grade = "F"

print("\n----- Result -----")
print("Average Marks:", round(average, 2))
print("Grade:", grade)