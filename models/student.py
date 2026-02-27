from models.person import Person

class Student(Person):
    def __init__(self, name, age, student_id, grade):
        super().__init__(name, age)
        self.student_id = student_id
        self.__grade = grade

    def info(self):  # Polymorphism — overrides parent
        return f"{super().info()} | ID: {self.student_id} | Grade: {self.__grade}"

    def get_grade(self):
        return self.__grade

    def update_grade(self, new_grade):
        self.__grade = new_grade