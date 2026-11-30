class Question:
    def __init__(self, question_id, topic, text, options, answer):
        self.question_id = question_id
        self.topic = topic
        self.text = text
        self.options = options
        self.answer = answer.upper()

    def valid(self):
        if self.topic.strip() == "" or self.text.strip() == "" or len(self.options) != 4:
            return False
        for option in self.options:
            if option.strip() == "":
                return False
        return self.answer in ["A", "B", "C", "D"]

    def check(self, answer):
        return answer.upper() == self.answer


class QuizManager:
    def __init__(self):
        self.questions = []
        self.latest_result = None

    def find(self, question_id):
        for question in self.questions:
            if question.question_id == question_id:
                return question
        return None

    def add_question(self, question):
        if type(question.question_id) != int or question.question_id <= 0 or self.find(question.question_id) != None or not question.valid():
            return False
        self.questions.append(question)
        return True

    def edit_question(self, question_id, topic, text, options, answer):
        question = self.find(question_id)
        if question == None:
            return False
        temp = Question(question_id, topic, text, options, answer)
        if not temp.valid():
            return False
        question.topic, question.text, question.options, question.answer = topic, text, options, answer.upper()
        return True

    def select_topics(self, topics):
        targets = []
        for topic in topics:
            if topic.strip() != "":
                targets.append(topic.strip().lower())
        selected = []
        for question in self.questions:
            if question.topic.lower() in targets:
                selected.append(question)
        return selected

    def take_quiz(self, selected):
        if len(selected) == 0:
            print("No questions available.")
            return
        answers = []
        for question in selected:
            print("\n" + question.text)
            for i in range(4):
                print(["A", "B", "C", "D"][i] + ". " + question.options[i])
            answers.append(get_answer())

        score = 0
        mistakes = []
        missed_ids = []
        for i in range(len(selected)):
            question = selected[i]
            if question.check(answers[i]):
                score = score + 1
            else:
                mistakes.append({"id": question.question_id, "text": question.text, "student": answers[i], "correct": question.answer})
                missed_ids.append(question.question_id)

        self.latest_result = {"score": score,"total": len(selected),"percentage": (score / len(selected)) * 100,"mistakes": mistakes,"missed_ids": missed_ids}



        self.show_result()


    def show_result(self):
        result = self.latest_result
        if result == None :
            print('No previous result.')
            return
        print(f"\nScore: {result['score']} / {result['total']} ({result['percentage']:.2f}%)")
        if len(result["mistakes"]) == 0:
            print("All answers are correct!")
            return
        print("\nIncorrect answers:")
        for mistake in result["mistakes"]:
            print("ID:", mistake["id"], "|", mistake["text"], "| Yours:", mistake["student"], "| Correct:", mistake["correct"])

    def revision_quiz(self):
        if self.latest_result == None:
            print("No previous quiz.")
            return
        missed = []
        for question_id in self.latest_result["missed_ids"]:
            question = self.find(question_id)
            if question != None:
                missed.append(question)
        if len(missed) == 0:
            print("No revision questions available.")
            return
        print("\nRevision Quiz")
        self.take_quiz(missed)

    def show_questions(self):
        if len(self.questions) == 0:
            print("No questions available.")
            return
        for question in self.questions:
            print("\nID:", question.question_id, "| Topic:", question.topic)
            print("Question:", question.text)
