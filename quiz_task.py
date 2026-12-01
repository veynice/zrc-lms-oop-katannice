from base_task import AcademicTask # type: ignore

class Quiz(AcademicTask):

    def __init__(self, title, max_points, questions):
        super().__init__(title, max_points)
        self.__total_questions = questions

    def submit_work(self):
        pass

    def grade_work(self, correct_answers):
        self.is_graded = True
        return (correct_answers / self.__total_questions) * self.max_points

    def get_details(self):
        return f"Quiz: {self.title}, Total Questions: {self.__total_questions}"quiz
