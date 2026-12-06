class Course:
    def __init__(self, course_name, course_code):
        self.__course_name = course_name
        self.__course_code = course_code
        self.__students = []

    def add_student(self, name):
        clean_name = name.strip()
        if not clean_name:
            print("Student name cannot be empty.")
        elif clean_name in self.__students:
            print(f"{clean_name} is already registered in this course.")
        else:
            self.__students.append(clean_name)

    def remove_student(self, name):
        if name in self.__students:
            self.__students.remove(name)
        else:
            print(f"{name} is not found in the registered list.")

    def display_students(self):
        print(f"Course: {self.__course_name}")
        print(f"Course Code: {self.__course_code}\n")
        print("Registered Students:")
        for index, student in enumerate(self.__students, start=1):
            print(f"{index}. {student}")

    def student_count(self):
        return len(self.__students)


course = Course("Advanced Programming", "APDS-06")

students_to_add = ["Veasna", "Dara", "Sna", "Lina", "Vanna"]
for student in students_to_add:
    course.add_student(student)

course.display_students()
print(f"\nTotal Students: {course.student_count()}")
