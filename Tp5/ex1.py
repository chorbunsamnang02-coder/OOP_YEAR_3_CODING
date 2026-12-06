class Student:
    def __init__(self , name , age , student_id):
        self.name = name
        self.age = age
        self.student_id =student_id
    def is_adult(self):
        if self.age < 18:
            return "No"
        else:
            return " Yes"
    def details(self):
        print("Student name :" ,self.name)
        print("Age : " , self.age)
        print("Student Id : " , self.student_id)
        print(f"Adult :  {self.is_adult()}")
st1= Student("Sna" , 19  , "st201")
st2= Student("Thyda" , 18 , "st327")
st3= Student("Jonh" ,  17, "st009")

st1.details()
st2.details()
st3.details()