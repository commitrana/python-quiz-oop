class QuizBrain:
    def __init__(self,q_list):
        self.question_number = 0
        self.score = 0
        self.questions_list = q_list

    def next_question(self):
        current_question = self.questions_list[self.question_number]
        self.question_number += 1
        ans = input(f"Q.{self.question_number}: {current_question.text} (True/False): ")
        self.check_answer(ans, current_question.answer)
    def still_has_questions(self):
        return self.question_number < len(self.questions_list)

    def check_answer(self, ans , correct_answer):
        if ans.lower() == correct_answer.lower():
            self.score += 1
            print("You got it right!")

        else:
            print("That's wrong")
        print(f"The correct answer was: {correct_answer}.")
        print(f"your current score is: {self.score}/{self.question_number}")
        print("\n")

