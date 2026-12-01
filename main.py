from abc import ABC, abstractmethod


class AcademicTask(ABC):

    def __init__(self, title, max_points):
        self.title = title
        self.max_points = max_points
        self.is_graded = False

    @abstractmethod
    def submit_work(self):
        pass

    @abstractmethod
    def grade_work(self) -> float:
        pass

    @abstractmethod
    def get_details(self):
        pass


class StudentProfile:
    def __init__(self, student_name, student_id):
        self.student_name = student_name
        self.student_id = student_id
        self.__total_score = 0
        self.__max_points = 100

    def add_points(self, points_earned):
        if points_earned < 0:
            raise ValueError("Cannot add negative points!")

        if self.__total_score + points_earned > self.__max_points:
            raise ValueError("Score exceeds maximum allowed points!")

        self.__total_score += points_earned

    def get_current_score(self):
        return self.__total_score


class CoursePortal:
    def __init__(self, course_name):
        self.course_name = course_name
        self.__is_locked = False

    def lock_portal(self):
        self.__is_locked = True
        print("Deadline passed. Portal locked.")

    def accept_submission(self, student_name):
        if self.__is_locked:
            raise ValueError("Error: Deadline has passed. Submission rejected.")
        else:
            print(f"Submission accepted from {student_name}.")


class Quiz(AcademicTask):

    def __init__(self, title, max_points, questions):
        super().__init__(title, max_points)
        self.__total_questions = questions
        self.correct_answers = 0

    def submit_work(self, correct_answers):
        self.correct_answers = correct_answers
        print(f"Quiz submitted: {self.title}")

    def grade_work(self):
        self.is_graded = True
        return (self.correct_answers / self.__total_questions) * self.max_points

    def get_details(self):
        print(f"[QUIZ] {self.title}")
        print(f"Max Points: {self.max_points}")
        print(f"Total Questions: {self.__total_questions}")


class Essay(AcademicTask):
    def __init__(self, title, max_points, minimum_words):
        super().__init__(title, max_points)
        self.__minimum_words = minimum_words
        self.submitted_word_count = 0

    def submit_work(self, word_count):
        self.submitted_word_count = word_count
        print(f"Essay submitted: {self.title}")

    def grade_work(self):
        self.is_graded = True

        if self.submitted_word_count >= self.__minimum_words:
            return self.max_points
        else:
            return self.max_points - (self.max_points * 0.20)

    def get_details(self):
        print(f"[ESSAY] {self.title}")
        print(f"Max Points: {self.max_points}")
        print(f"Submitted Words: {self.submitted_word_count}")
        print(f"Minimum Words Required: {self.__minimum_words}")


class BatchGrader:
    def process_grades(self, assignment_list, student_profile):
        print(f"--- Running Auto-Grader for {student_profile.student_name} ---")

        for assignment in assignment_list:
            assignment.get_details()
            score = assignment.grade_work()
            student_profile.add_points(score)

        print(f"\nFinal Grade Processed! Total Score: {student_profile.get_current_score()}")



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
