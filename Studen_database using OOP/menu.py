from Operation import ops
filename="Studentdatabase.txt"

class menu:
    def __init__(self):
        self.studentlist=ops.studentlist
        print(f"Loading student records from {filename}... Done!")
    
    def run_menu(self):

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
                ops.add_student()
            elif choice == "2":
                ops.view_student()
            elif choice == "3":
                ops.search_student()
            elif choice == "4":
                ops.remove_student()
            elif choice == "5":
                print("Thank you for using the Student Record Management System. Goodbye!")
                break
            else:
                print("Invalid choice. Please try again.")
    
Menu=menu()
Menu.run_menu()
