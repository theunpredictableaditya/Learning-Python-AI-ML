students = {}

def add_student():
    student_id = int(input("Enter student's id: "))
    
    if student_id in students:
        print("Student already exist.")
    
    else:
        name = input("Enter name: ")
        age = int(input("Enter age: "))
        course = input("Enter course: ")
        
        students[student_id] = {
            "name": name,
            "age": age,
            "course": course
        }
        print("Student added successfully...")
      
def search_student():
    student_id = int(input("Enter student's id: "))
    
    if student_id in students:
        student = students[student_id]
        
        print("\n---Student found---")
        print(f"ID     : {student_id}")
        print(f"Name   : {student['name']}")
        print(f"Age    : {student['age']}")
        print(f"Course : {student['course']}")
        
    else:
        print('Student not found...')
        
def update_student():
    student_id = int(input("Enter student's id: "))
    
    if student_id in students:
        student = students[student_id]
        
        student['name'] = input("Enter name: ")
        student['age'] = input("Enter age: ")
        student['course'] = input("Enter course: ")
        
        print("Student updated successfully...")
        
    else:
        print("Student not found...")
        
def delete_student():
    student_id = int(input("Enter student's id: "))
    
    if student_id in students:
        del students[student_id]
        print("Student deleted successfully...")
    
    else:
        print("Student not found...")
        
def display_student():
    if not students:
        print("Student data is not available...")
        return
    
    print("\n---All Students Data---")
    
    for student_id, student in students.items():
        print(
            f"ID     : {student_id} |"
            f"Name   : {student['name']} |"
            f"Age    : {student['age']} |"
            f"Course : {student['course']} "
        )
        
while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. Search Student")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Display Students")
    print("6. Exit")
    
    choice = int(input("\nEnter your choice: "))
    
    if choice == 1:
        add_student()
        
    elif choice == 2:
        search_student()
        
    elif choice == 3:
        update_student()
        
    elif choice == 4:
        delete_student()
        
    elif choice == 5:
        display_student()
        
    elif choice == 6:
        print("Program terminated...")
        break
    else:
        print("Invalid choice")