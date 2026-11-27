
import logging

from logging_config import setup_logging

from students.add_student import Add_Student
from students.delete_student import Delete_Student
from students.search_student import Search_Student
from students.view_student import View_Student


logger = logging.getLogger("student_management")


def main():

    # Configure logging
    setup_logging()

    logger.info("Student Management Application started")

    print("===== WELCOME TO STUDENT MANAGEMENT SYSTEM =====")

    while True:

        print("\n========== STUDENT MENU ==========")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter your choice: ")

        # Add Student
        if choice == "1":

            name = input("Enter student name: ").strip()

            if not name:
                logger.error("Invalid name entered")
                print("Please enter a valid name!")
                continue
                

            try:
                age = int(input("Enter student age: "))
            except ValueError:
                logger.error("Invalid age entered")
                print("Please enter a valid age!")
                continue

            s_class = input("Enter student class: ")

            student = Add_Student(name, age, s_class)

            print(student.add_student())

        # View All Students
        elif choice == "2":

            view = View_Student()
            result = view.view_student()

            if result is not None:
                print("\n===== STUDENT RECORDS =====")

                for student in result:
                    print(student)
            else:
                print("No students found!")

        # Search Student
        elif choice == "3":

            roll_num = input("Enter student roll number: ")

            search = Search_Student()
            result = search.search_student(roll_num)

            if result is not None:
                print("\nStudent found:")
                print(result)
            else:
                print("Student not found!")

        # Delete Student
        elif choice == "4":

            roll_num = input("Enter roll number to delete: ")

            delete = Delete_Student()
            result = delete.delete_student(roll_num)

            print(result)

        # Exit
        elif choice == "5":

            logger.info("Student Management Application exited")

            print("Thank you for using Student Management System!")
            break

        else:

            logger.warning("Invalid menu choice: %s", choice)
            print("Invalid choice! Please select between 1 and 5.")


if __name__ == "__main__":
    main()
