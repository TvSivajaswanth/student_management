import logging

logger = logging.getLogger("student_management.students.add_student")

students = {}

next_roll_num = 1

class Add_Student:

    def __init__(self,name,age,s_class):

        self.name = name
        self.age = age
        self.s_class = s_class
         
    def add_student(self):
        global next_roll_num
        roll_num = next_roll_num

        new_student = {"name":self.name,"age":self.age,"class":self.s_class,"Roll_number":roll_num}
        students[roll_num] = new_student

        next_roll_num+=1

        logger.info(f"Student named: %s is added ! roll number is: %s.",self.name,roll_num)

        return f"Student successfully joined our school. Roll number is {roll_num}"

         




        
