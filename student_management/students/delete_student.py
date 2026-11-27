import logging
from students.add_student import students

logger = logging.getLogger("student_management.students.delete_student")

class Delete_Student:

    def delete_student(self,roll_num):
        try:
            roll_num= int(roll_num)
        except (ValueError,TypeError):
            logger.error("Invalid roll number: %s", roll_num)
            return "Please enter a valid numeric roll number."        

        
        for s in students:
                removed_student = students.pop(roll_num)
                students.pop(s)
                logger.info("Removed Student Details: %s",removed_student)
                return f"Student successfully Removed from school. Roll number is {roll_num}"
            
        logger.warning("Student with roll number %s not found", roll_num)
        return f"Student Roll number not found!,{roll_num}"         