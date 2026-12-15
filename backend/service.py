from backend.question_bank import QUESTIONS, public_questions

VERSION = "1.5.0"
SCORES = [80, 90, 70]

def questions():
    return public_questions()

def grade(answers):
    return sum(str(answers.get(str(k), "")) == q["answer"] for k, q in QUESTIONS.items()) * 50

def report(scores=None):
    return None
