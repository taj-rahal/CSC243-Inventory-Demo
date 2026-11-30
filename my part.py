def save_data(self):
        with open("quiz_data.txt", "w") as file:
            file.write(str(len(self.questions)) + "\n")
            for question in self.questions:
                for item in [str(question.question_id), question.topic.replace("\n", " "), question.text.replace("\n", " ")] + [o.replace("\n", " ") for o in question.options] + [question.answer]:
                    file.write(item + "\n")
            if self.latest_result == None:
                file.write("NONE\n")
            else:
                r = self.latest_result
                file.write("RESULT\n" + str(r["score"]) + "\n" + str(r["total"]) + "\n" + str(len(r["mistakes"])) + "\n")
                for m in r["mistakes"]:
                    for val in [str(m["id"]), m["text"].replace("\n", " "), m["student"], m["correct"]]:
                        file.write(val + "\n")
        print("Data saved.")

def load_data(self):
        try:
            with open("quiz_data.txt", "r") as file:
             lines = file.read().splitlines()
        except OSError:
            print("File not found.")
            return

        try:
            idx = 0
            count = int(lines[idx]); idx = idx + 1
            loaded = []
            for _ in range(count):
                question_id = int(lines[idx]); idx = idx + 1
                topic = lines[idx]; idx = idx + 1
                text = lines[idx]; idx = idx + 1
                opts = [lines[idx], lines[idx + 1], lines[idx + 2], lines[idx + 3]]; idx = idx + 4
                ans = lines[idx]; idx = idx + 1
                question = Question(question_id, topic, text, opts, ans)
                if not question.valid() or question_id <= 0:
                    raise ValueError
                for existing in loaded:
                    if existing.question_id == question_id:
                        raise ValueError
                loaded.append(question)

            status = lines[idx]; idx = idx + 1
            result = None
            if status == "RESULT":
                score = int(lines[idx]); total = int(lines[idx + 1]); num_m = int(lines[idx + 2]); idx = idx + 3
                mistakes = []
                missed_ids = []
                for _ in range(num_m):
                    m_id = int(lines[idx])
                    mistakes.append({"id": m_id, "text": lines[idx + 1], "student": lines[idx + 2], "correct": lines[idx + 3]})
                    missed_ids.append(m_id)
                    idx = idx + 4
                result = {"score": score, "total": total, "percentage": (score / total) * 100,"mistakes": mistakes, "missed_ids": missed_ids}
                

            self.questions = loaded
            self.latest_result = result
            print("Data loaded.")
        except (ValueError, IndexError, ZeroDivisionError):
            print("Invalid file. Data was not changed.")


def get_id():
    while True:
        val = input("Question ID: ").strip()
        if val.isdigit() and int(val) > 0:
            return int(val)
        print("Enter a positive whole number.")


def get_text(prompt):
    while True:
        val = input(prompt).strip()
        if val != "":
            return val
        print("This field cannot be empty.")


def get_options():
    options=[]
    for c in ["A", "B", "C", "D"]:
        options.append(get_text('Options '+ c + ": "))
    return options


def get_answer():
    while True:
        answer = input("Answer (A-D): ").strip().upper()
        if answer in ["A", "B", "C", "D"]:
            return answer
        print("Invalid answer.")


def add_samples(manager):
    samples = [
        (1, "Biology", "What is the powerhouse of the cell?", ["Nucleus", "Mitochondria", "Ribosome", "Golgi"], "B"),
        (2, "Biology", "What carries genetic information?", ["ATP", "RNA", "DNA", "Glucose"], "C"),
        (3, "Biology", "Where does glycolysis occur?", ["Cytoplasm", "Nucleus", "Matrix", "Chloroplast"], "A"),
        (4, "Biology", "Which organelle performs photosynthesis?", ["Ribosome", "Lysosome", "Nucleus", "Chloroplast"], "D"),
        (5, "Python", "Which keyword defines a function?", ["function", "def", "define", "fun"], "B"),
        (6, "Python", "Which data type stores multiple values?", ["int", "float", "list", "bool"], "C"),
        (7, "Python", "Which loop repeats while a condition is true?", ["while", "if", "def", "return"], "A"),
        (8, "Python", "What is 2 + 3?", ["4", "6", "8", "5"], "D"),]
    for s in samples:
        manager.add_question(Question(s[0], s[1], s[2], s[3], s[4]))



manager = QuizManager()
add_samples(manager)

while True:
        print("\nQUIZ PRACTICE APPLICATION")
        print("1. Add Question\n2. Edit Question\n3. Take Quiz\n4. Revision Quiz\n5. View Result\n6. Save\n7. Load\n8. Show Questions\n9. Exit")
        c = input("Enter choice: ").strip()

        if c == "1":
            qid = get_id()
            if manager.find(qid) != None:
                print("Question ID already exists.")
            else:
                q = Question(qid, get_text("Topic: "), get_text("Question: "), get_options(), get_answer())
                print("Question added." if manager.add_question(q) else "Invalid question.")
        elif c == "2":
            qid = get_id()
            if manager.find(qid) == None:
                print("Question not found.")
            else:
                ok = manager.edit_question(qid, get_text("New topic: "), get_text("New question: "), get_options(), get_answer())
                print("Question updated." if ok else "Invalid information.")
        elif c == "3":
            manager.take_quiz(manager.select_topics(get_text("Choose topic(s), comma-separated: ").split(",")))
        elif c == "4":
            manager.revision_quiz()
        elif c == "5":
            manager.show_result()
        elif c == "6":
            manager.save_data()
        elif c == "7":
            manager.load_data()
        elif c == "8":
            manager.show_questions()
        elif c == "9":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Enter 1-9.")