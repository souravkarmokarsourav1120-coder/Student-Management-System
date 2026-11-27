# Student Management System.................................

# Parent Class
class Student:

    def __init__(self, name, student_id, email, age, department):
        self.name = name
        self.student_id = student_id
        self.__email = email  # Encapsulation
        self.age = age
        self.department = department

    # Getter method for private email
    def get_email(self):
        return self.__email

    # Display student information................................
    def display_info(self):
        print("\n----- Student Information -----")
        print("Name:", self.name)
        print("Student ID:", self.student_id)
        print("Email:", self.__email)
        print("Age:", self.age)
        print("Department:", self.department)

    # Student calculate result....................................
    def calculate_result(self, *marks):
        if len(marks) == 0:
            return "No marks provided"

        total = sum(marks)
        average = total / len(marks)

        if average >= 80:
            grade = "A+"
        elif average >= 70:
            grade = "A"
        elif average >= 60:
            grade = "A-"
        elif average >= 50:
            grade = "B"
        elif average >= 40:
            grade = "C"
        else:
            grade = "F"

        return f"Total: {total}, Average: {average:.2f}, Grade: {grade}"

    def get_student_type(self):
        return "General Student"


# Child Class 1
class UndergraduateStudent(Student):

    def __init__(self, name, student_id, email, age, department, semester):
        super().__init__(name, student_id, email, age, department)
        self.semester = semester

    # Method Overriding
    def get_student_type(self):
        return "Undergraduate Student"

    def display_info(self):
        super().display_info()
        print("Semester:", self.semester)
        print("Student Type:", self.get_student_type())


# Child Class 2
class GraduateStudent(Student):

    def __init__(self, name, student_id, email, age, department, research_topic):
        super().__init__(name, student_id, email, age, department)
        self.research_topic = research_topic

    # Method Overriding
    def get_student_type(self):
        return "Graduate Student"

    def display_info(self):
        super().display_info()
        print("Research Topic:", self.research_topic)
        print("Student Type:", self.get_student_type())
