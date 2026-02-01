FILE_NAME = "students.txt"
students = []

#load student from file
def load_records():
    try:
        with open(FILE_NAME, "r") as file:
            lines= [line.strip() for line in file if line.strip()]
            for i in range(0, len(lines), 4):
                if i + 3 < len(lines):  
                    students.append({
                        "name": lines[i],
                        "roll": lines[i+1],
                        "email": lines[i+2],
                        "department": lines[i+3]
                    })
    except FileNotFoundError:
        pass 
    return students

#add student
def add_student(students):
    name = input("Enter Student Name: ").strip()
    roll = input("Enter Roll Number: ").strip()
    email = input("Enter Email: ").strip()
    dept = input("Enter Department: ").strip()

    if not name or not roll or not email or not dept:
        print("Error: Empty input is not allowed.")
        return
    if not roll.isdigit():
        print("Error: Roll number must be an integer.")
        return
    if any(s["roll"] == roll for s in students):
        print("Error: Roll number already exists for another student.")
        return
    
    students.append({"name": name, "roll": roll, "email": email, "department": dept})
    save_records(students)
    print("Student record added successfully!")

#view students
def view_students(students):
    if not students:
        print("No student records found.")
        return
    print("===== All Students =====")
    i = 1
    for s in students:
        print(f"{i}. Name : {s['name']}\nRoll : {s['roll']}\nEmail : {s['email']}\nDepartment : {s['department']}\n")
        i += 1

#search students
def search_student(students):
    term = input("Enter search term (name/email/roll): ").lower()
    results = [s for s in students if term in s["name"].lower() or term in s["email"].lower() or term == s["roll"]]
    if results:
        print("Search Result:")
        i=1
        for s in results:
            print(f"{i}. Name : {s['name']}\nRoll : {s['roll']}\nEmail : {s['email']}\nDepartment : {s['department']}\n")
            i=i+1
    else:
        print("No matching student found.")

#remove student
def remove_student(students):
    roll = input("Enter the roll number of the student to delete: ").strip()
    for s in students:
        if s["roll"] == roll:
            confirm = input(f"Are you sure you want to delete student with roll number {roll}? (y/n): ").lower()
            if confirm == "y":
                students.remove(s)
                save_records(students)
                print("Student record deleted successfully!")
            return
    print("Error: Student with given roll number not found.")

#save in file
def save_records(students): 
    with open(FILE_NAME, "w") as file:
        for s in students:
            file.write(f"{s["name"]}\n")
            file.write(f"{s["roll"]}\n")
            file.write(f"{s["email"]}\n")
            file.write(f"{s["department"]}\n\n")
    # with open(FILE_NAME,"r") as file:
    #     print(file.read())

def menu():
    students = load_records()
    print(f"Loading student records from {FILE_NAME}... Done!")

    while True:
        print("\n=========== MENU ===========")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Remove Student")
        print("5. Exit")
        print("============================\n")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            remove_student(students)
        elif choice == "5":
            print("Thank you for using the Student Record Management System. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

menu()