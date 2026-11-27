
# Import Classes
from student import Student, UndergraduateStudent, GraduateStudent


# Create Student Object
student1 = Student(
    "Rahim",
    "S101",
    "rahim@gmail.com",
    20,
    "CSE"
)

# Create Undergraduate Student Object
student2 = UndergraduateStudent(
    "Karim",
    "S102",
    "karim@gmail.com",
    22,
    "CSE",
    "6th Semester"
)

# Create Graduate Student Object
student3 = GraduateStudent(
    "Sourav",
    "S103",
    "sourav@gmail.com",
    25,
    "CSE",
    "Artificial Intelligence"
)


# Display Information
student1.display_info()
print("Student Type:", student1.get_student_type())

student2.display_info()

student3.display_info()


# Calculate Results
print("\n----- Student Results -----")

print("Student 1:", student1.calculate_result(85, 90, 80))

print("Student 2:", student2.calculate_result(75, 80, 85, 90))

print("Student 3:", student3.calculate_result(90, 95, 88))


# Encapsulation Example
print("\n----- Encapsulation -----")
print("Student Email:", student1.get_email())


# Polymorphism Example
print("\n----- Polymorphism -----")

students = [student1, student2, student3]

for student in students:
    print(student.name, ":", student.get_student_type())
