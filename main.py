from essay_task import Essay
from portal import CoursePortal
from student import StudentProfile
from quiz_task import Quiz
from auto_grader import BatchGrader


student = StudentProfile("Venice", "2026-02-14")
portal = CoursePortal("CS101")

portal.accept_submission(student.student_name)

quiz1 = Quiz("Python", 20, 10)
quiz1.submit_work(8)

quiz2 = Quiz("Hieroglyphics", 25, 10)
quiz2.submit_work(9)

essay1 = Essay("The Hunger of The Games", 30, 1000)
essay1.submit_work(1200)

essay2 = Essay("Cat and Mice", 25, 500)
essay2.submit_work(350)

mixed_list = [quiz1, quiz2, essay1, essay2]

batch = BatchGrader()
batch.process_grades(mixed_list, student)