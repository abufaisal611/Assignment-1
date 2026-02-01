filename="Studentdatabase.txt"

class database:

    def __init__(self):
        self.studentlist=[]      
        
    #load student list
    def load_student(self):
        try:
            with open(filename,"r") as file:
                lines=[line.strip() for line in file if line.strip()]
                for i in range(0,len(lines),4):
                    if i+3 < len(lines):
                        self.studentlist.append({
                            "name": lines[i],
                            "roll": lines[i+1],
                            "email": lines[i+2],
                            "dept": lines[i+3]
                        })
        except FileNotFoundError:
            pass
        return self.studentlist
    
    #save student list
    def save_student(self):
        with open(filename, "w") as file:
            for s in self.studentlist:
                file.write(f"{s["name"]}\n")
                file.write(f"{s["roll"]}\n")
                file.write(f"{s["email"]}\n")
                file.write(f"{s["dept"]}\n\n")
    
data=database()




