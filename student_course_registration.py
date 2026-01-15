class Course:
    def __init__(self, course_code, course_title):
        self.course_code = course_code
        self.course_title = course_title


class Student:
    def __init__(self, name, matric_number):
        self.name = name
        self.matric_number = matric_number
        self.registered_courses = []

    def register_course(self, course):
        self.registered_courses.append(course)
        print("Course registered successfully!")

    def view_courses(self):
        if not self.registered_courses:
            print("No courses registered yet.")
        else:
            print("Registered Courses:")
            for course in self.registered_courses:
                print(course.course_code, "-", course.course_title)


print("=== Student Course Registration System ===")

name = input("Enter student name: ")
matric = input("Enter matric number: ")

student = Student(name, matric)

while True:
    print("\n1. Register Course")
    print("2. View Registered Courses")
    print("3. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        code = input("Enter course code: ")
        title = input("Enter course title: ")
        course = Course(code, title)
        student.register_course(course)

    elif choice == "2":
        student.view_courses()

    elif choice == "3":
        print("Exiting system...")
        break

    else:
        print("Invalid option!")
