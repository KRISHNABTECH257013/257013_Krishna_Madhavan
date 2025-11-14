# Grading System for Multiple Students

# List of students and their marks
students = {
    "Alice": 92,
    "Bob": 67,
    "Charlie": 34,
    "Diana": 89,
    "Ethan": 98
}

# Function to determine grade
def get_grade(marks):
    if marks > 95:
        return "A++"
    elif marks > 88:
        return "A"
    elif marks >= 65:
        return "B"
    elif marks >= 35:
        return "C"
    else:
        return "Fail"

# Loop through each student
for name, marks in students.items():
    grade = get_grade(marks)
    print(f"Student: {name}\scored\ tMarks: {marks}\tGrade: {grade}")
  
  
def square(num):
    return num ** 2

num = int(input("Enter a number: "))
print("The square is:", square(num))
  
    