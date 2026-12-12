class Student:
    def __init__(self, name, student_id, grades):
        self.name = name
        self.student_id = student_id
        self.grades = grades
    def __str__(self):
        return f"Student: {self.name} (ID: {self.student_id}) | Grades: {self.grades}"
    def __len__(self):
        return len(self.grades)
    def calculate_average(self):
        if len(self.grades) == 0:
            return 0.0
        return sum(self.grades) / len(self.grades)
    def __repr__(self):
        return f"Student('{self.name}', '{self.student_id}', {self.grades})"

student1 = Student("Sokha", "ST001", [85, 90, 78, 92])
print(student1)
print("Number of grades:", len(student1))
print(f"Average grade: {student1.calculate_average():.2f}")
print("Object representation:", repr(student1))
