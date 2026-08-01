#Count the number of student 
numOfStudents = int(input("Enter Total Studend"))

#Data Storage 

studentData = []

#inserting data

for i in range(numOfStudents):
    print(f"Enter the Data of Students {i+1}")
    name = (input("name:-"))
    roll_no = int(input("Roll No:-"))
    marks = int(input ("Marks:-"))

    if marks > 95:
        grade = "A"
    elif marks > 80:
        grade = "B"
    elif marks > 70:
        grade = "C" 
    elif marks >= 33:
          grade = "D"
    else:
        grade = "F" 

    students = {
        "name": name,
        "roll_no": roll_no,
        "marks" : marks,
        "grade" : grade 
    }

    studentData.append(students)
#data Printing 
print("All the students Data: \n")

for s in studentData:
    print(f"{s['name']} - Roll numbern: {s['roll_no']}Marks{s['marks']} - Grades{s['grade']}")
#passed students 
print("Students who are Passed: ")

for s in studentData:
    if s['marks'] >= 33:
        print(f"{s['name']}- Marks: {s['marks']}")