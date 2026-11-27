
import logging
from students.add_student import students

logger = logging.getLogger("student_management.students.view_student")


class View_Student:

    def view_student(self):

        if not students:
            logger.warning("No student records available")
            return None

        # Return all student records
        logger.debug("Viewing all student records")

        return [student.copy() for student in students.values()]
