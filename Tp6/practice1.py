class Employee:
    def __init__(self , name , position , salary):
        self.__name = name
        self.__position =position
        self.__salary= salary
    def get_name(self):
        return self.__name
    def get_position(self):
        return self.__position
    def get_salary(self):
        return self.__salary
    def set_salary(self , salary):
        if salary>0:
            self.__salary=salary
        else:
            raise ValueError("Salary must be greater than 0")
    def Display_employee(self):
        print(f"Employee name : {self.__name}" )
        print(f"Position :{self.__position}")
        print(f"Salary :{self.__salary}\n")
    def __str__(self):
        return(
        f"Employee name : {self.__name} \n"
        f"Position :{self.__position} \n"
        f"Salary :{self.__salary} \n"
        )
Employee1 = Employee("John" , "Manager" , 5000)
Employee2 = Employee("Dara" , "Developer" , 4000)
Employee3 = Employee("Sophea" , "Designer" , 3500)
Employee1.Display_employee()
print(Employee2)
print(Employee3)
