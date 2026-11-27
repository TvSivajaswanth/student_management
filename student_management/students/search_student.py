import logging
from students.add_student import students

logger =  logging.getLogger("student_management.students.search_student")



class Search_Student:

    def search_student(self,roll_num):

        try:
            roll_num = int(roll_num)
        except (ValueError,TypeError):
            logger.error("Invalid roll number: %s", roll_num)
            return None 

       
        if students.get(roll_num):
            search_student = students.get(roll_num)
            
            logger.info("Searching student called:%s by roll number",search_student["name"])

            return search_student

        logger.warning("Student with roll number %s not found", roll_num)

        
        return None
               