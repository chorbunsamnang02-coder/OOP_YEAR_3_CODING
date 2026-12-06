class Employee:
    company="ITC"
    employee_count=0
    def __init__(self , name , position , salary):
        self.name = name
        self.position =position
        self.salary= salary
        Employee.employee_count += 1
       
    def display_info(self):
        
        print(f"Employee : {self.name}" )
        print(f"Position :{self.position}")
        print(f"Salary :{self.salary}\n")
    @classmethod
    def get_employee_count(cls):
        
        return cls.employee_count

Employee1 = Employee("John" , "Manager" , 5000)
Employee2 = Employee("Dara" , "Developer" , 4000)
Employee3 = Employee("Sophea" , "Designer" , 3500)
Employee4 = Employee("Vanna" , "Tester" , 3000 ,)
print("Company : ",Employee1.company)
Employee1.display_info()
print("Company : ",Employee2.company)
Employee2.display_info()
print("Company : ",Employee3.company)
Employee3.display_info()
print("Company : ",Employee4.company)
Employee4.display_info()
print(f"Total employees: {Employee.get_employee_count()}")