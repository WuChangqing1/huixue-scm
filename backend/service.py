VERSION = "1.5.0"
QUESTIONS = [{"id": 1, "text": "2 + 2 = ?", "answer": "4"}, {"id": 2, "text": "HTTP status for success?", "answer": "200"}]
SCORES = [80, 90, 70]

def questions():
    return [{"id": q["id"], "text": q["text"]} for q in QUESTIONS]

def grade(answers):
    return sum(str(answers.get(str(q["id"]), "")) == q["answer"] for q in QUESTIONS) * 50

def report(scores=None):
    return None
