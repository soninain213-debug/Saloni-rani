#EMPLOYEE PAYROLL MANAGEMENT SYSTEM:
class Employee:
    def __init__(self,name,emp_id,emp_type,salary,hours):
        self.name=name
        self.emp_id=emp_id
        self.emp_type=emp_type #full time or part time
        self._salary=salary #protected.
        self.hours=hours
    def display_info(self):
        print(f"Name of the employee is : {self.name}\n Employee's id is : {self.emp_id}\n Employee type is : {self.emp_type}\n Salary of employee is : {self._salary}\n hours: {self.hours}")
    def Show_file(self):#abstraction method
        return f"{self.name},{self.emp_id},{self.emp_type},{self._salary},{self.hours}\n"
def add_employees():#exception handling
        try:
            name=input("Enter employee's name:")
            emp_id=input("Enter employee's id:")
            emp_type=input("Enter Type of employee(Part Time/Full Time):")
            salary=float(input("Enter salary:"))
            hours=float(input("Enter hours:"))
            if salary<0:
               raise ValueError("Salary cannot be negative!!!!")
            emp=Employee(name,emp_id,emp_type,salary,hours)#save to file permanently
            with open("employee.txt","a") as file:
               file.write(emp.Show_file())
            print("Employee Record Added Successfully!!!!!!")
        except ValueError as i:
            print("Error!!!!!!!",i)
        except IOError:
            print("Error Writing to file")
def show_employees():
        try:
            with open("employee.txt","r")  as file:
                data=file.readlines()
            if not data:
                print("No Records Found")
            else:
                print("------EMPLOYEE RECORDS-------EMPLOYEE RECORDS!------")
                for line in data:
                    name,emp_id,emp_type,salary,hours=line.strip().split(",")
                    print(f"Name: {name},ID:{emp_id},Type: {emp_type},Salary: {salary},hours: {hours}")
        except FileNotFoundError:
            print("File not found! Please add employees")
        except Exception as e:
            print("Error---------Firstly read the file clearly",e)
while True:
    print("-----------Employee Payroll System----------")
    print("1.Add Employee")
    print("2.Show All Employee")
    print("3.Save & Exit")
    
    Choice=int(input("Enter your  choice:"))
    if Choice==1:
        add_employees()
    elif Choice==2:
        show_employees()
    elif Choice==3:
        print(".....Gudbye......")
        break
    else:
        print("Invalid choice!please try again.")