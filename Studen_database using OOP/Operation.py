from Data_handler import data

class operation:
    def __init__(self):
        self.studentlist=data.load_student()
    
    #Add New Student
    def add_student(self):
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
        if any(s["roll"] == roll for s in self.studentlist):
            print("Error: Roll number already exists for another student.")
            return
    
        self.studentlist.append({"name": name, "roll": roll, "email": email, "dept": dept})
        data.save_student()
        print("Student record added successfully!")
    
    
    ##View Student
    def view_student(self):
        # data.load_student()
        if not self.studentlist:
            print("No student records found.")
            return
        print("===== All Students =====")
        i = 1
        for s in self.studentlist:
            print(f"{i}. Name : {s['name']}\nRoll : {s['roll']}\nEmail : {s['email']}\nDepartment : {s['dept']}\n")
            i += 1
    
    #Search Student
    def search_student(self):
        term = input("Enter search term (name/email/roll): ").lower()
        results = [s for s in self.studentlist if term in s["name"].lower() or term in s["email"].lower() or term == s["roll"]]
        if results:
            print("Search Result:")
            i=1
            for s in results:
                print(f"{i}. Name : {s['name']}\nRoll : {s['roll']}\nEmail : {s['email']}\nDepartment : {s['dept']}\n")
                i=i+1
        else:
            print("No matching student found.")
    
    #Remove Student
    def remove_student(self):
        roll = input("Enter the roll number of the student to delete: ").strip()
        for s in self.studentlist:
            if s["roll"] == roll:
                confirm = input(f"Are you sure you want to delete student with roll number {roll}? (y/n): ").lower()
                if confirm == "y":
                    self.studentlist.remove(s)
                    data.save_student()
                    print("Student record deleted successfully!")
                return
        print("Error: Student with given roll number not found.")


ops=operation()