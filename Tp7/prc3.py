class TheoryCourse():
    def study_theory(self):
        print("Study mathematical theory .")
class PracticalCourse:
    def do_practise(self):
        print("Performing practical programming")

class DataScienceCourse(TheoryCourse ,PracticalCourse):
    def course_info(self):
        print("Course : Data Science .")

Course1=DataScienceCourse()
Course1.study_theory()
Course1.do_practise()
Course1.course_info()

