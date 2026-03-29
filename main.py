class Student:
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade

    def get_info(self):
        return f"Name: {self.name}, Age: {self.age}, Grade: {self.grade}"

    def update_grade(self, new_grade):
        self.grade = new_grade
        print(f"{self.name} ning bahosi yangilandi!")

    def is_passed(self):
        if self.grade >= 60:
            return True
        return False


class StudentManager:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)
        print(f"{student.name} qo'shildi.")

    def show_students(self):
        print("\nTalabalar ro'yxati:")
        for student in self.students:
            print(student.get_info())

    def find_student(self, name):
        for student in self.students:
            if student.name == name:
                return student
        return None

    def passed_students(self):
        print("\nO'tgan talabalar:")
        for student in self.students:
            if student.is_passed():
                print(student.get_info())


def main():
    manager = StudentManager()

    s1 = Student("Ali", 18, 75)
    s2 = Student("Vali", 19, 55)
    s3 = Student("Sami", 20, 82)

    manager.add_student(s1)
    manager.add_student(s2)
    manager.add_student(s3)

    manager.show_students()

    student = manager.find_student("Vali")
    if student:
        student.update_grade(65)

    manager.passed_students()


main()
