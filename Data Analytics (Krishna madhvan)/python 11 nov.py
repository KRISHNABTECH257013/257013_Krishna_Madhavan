a=["rachit","vaishnavi",'shalini,12']
print(a)

a=(1,"rachit",True)
print(a[1:3])

a=(1,2,3,4,5,"rachit","vaishnavi")
print(a)


a={"name":"rachit","age":"21","college":"abc"}
print(a["name"])

i=7 
while i<10:
    i+=1
    
    
    count=[5]
    while count >0:
        if count %2 == 0:
            print(f"{count}is even")
        else:
            print(f"{count}id odd")
            count-=1
            
            
            nums=[1,2,3,4,5,6,7,8,9]
            
            for num in nums:
                if num %2 ==0:
                    print(f"{num}is even")
                else:
                    print(f"{num}is odd")
                    
            
for i in range(1,11,2):
    print(i)
  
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
    print(f"Student: {name}\tMarks: {marks}\tGrade: {grade}")
    
    
    
    
    
    
    
    # Student Grades Program

# Array of student marks
a = (62, 75, 83.23, 45, 55, 35, 88, 92, 100)

# Loop through each mark and decide the grade
for marks in a:
    if marks > 95:
        grade = "A++"
    elif marks > 88:
        grade = "A"
    elif marks >= 65:
        grade = "B"
    elif marks >= 35:
        grade = "C"
    else:
        grade = "Fail"
    
    print(f"Marks: {marks} -> Grade: {grade}")


            

