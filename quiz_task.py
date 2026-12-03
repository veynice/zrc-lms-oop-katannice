from base_task import AcademicTask # type: ignore

class Quiz(AcademicTask):

    def __init__(self, title, max_points, questions):
        super().__init__(title, max_points)
        self.__total_questions = questions
        self.correct_answers = 0

    def submit_work(self, correct_answers):
        self.correct_answers = correct_answers
        print(f"Quiz '{self.title}' submitted with {self.correct_answers} correct answers out of {self.__total_questions} questions.")

    def grade_work(self):
        self.is_graded = True
        return (self.correct_answers / self.__total_questions) * self.max_points

    def get_details(self):
        print(f"[QUIZ] {self.title}")
        print(f"Max Points: {self.max_points}")
        print(f"Total Questions: {self.__total_questions}")