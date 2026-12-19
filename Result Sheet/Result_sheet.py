def students():
    total_students = int(input("Enter the total number of students: "))
    student_data = []
    for i in range(total_students):
        print(f"\nEnter details for student {i+1}:")
        name = input("Name : ")
        while True:
            try:
                marks = float(input("Marks : "))
                if marks < 0 or marks > 100:
                    print("Invalid input. Please enter a value between 0 and 100.")
                    continue
                break
            except ValueError:
                print("Invalid input. Please enter a numeric value for marks.")
        student_data.append({"Name": name, "Marks": marks})
        
    return student_data

def calculate_average(student_data):
    total_marks = sum(student['Marks'] for student in student_data)
    average_marks = float(total_marks / len(student_data))
    return average_marks

def find_topper(student_data):
    topper = max(student_data, key = lambda x : x['Marks'])
    return topper

def calculate_grade(marks):
    if marks >= 80:
        return 'A+'
    if marks >= 70:
        return 'A'
    if marks >= 60:
        return 'A-'
    if marks >= 50:
        return 'B'
    if marks >= 40:
        return 'C'
    if marks >= 33:
        return 'D'
    if marks < 33:
        return 'F'

def show_result_sheet(student_data):
    print("\nResult Sheet:")
    for student in student_data:
        print(f"\nName: {student['Name']}, \nMarks: {student['Marks']}, \nGrade: {calculate_grade(student['Marks'])}")
        
        