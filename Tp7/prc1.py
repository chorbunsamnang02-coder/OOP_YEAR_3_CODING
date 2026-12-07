class Employee:
    def __init__(self , name , salary):
        self.name = name
        self.salary= salary
    def display_info(self):
        print("Employee name:", self.name)
        print("salary :" , self.salary)

class Manager(Employee):
    def __init__(self, name , salary , department):
        super().__init__(name,salary)
        self.department = department
    def display_info(self):
        super().display_info()
        print("Department : " , self.department,"\n")

class Developer(Employee):
    def __init__(self ,name , salary, programming_language):
        super().__init__(name , salary)
        self.programming_lg =programming_language
    def display_info(self):
        super().display_info()
        print("Programming Language :" , self.programming_lg)
manager1 = Manager("Visal", 1500, "Data Science")
developer1 = Developer("Dara", 1200, "Python")
manager1.display_info()
developer1.display_info()
        
