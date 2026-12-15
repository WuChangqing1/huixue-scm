QUESTIONS = {1: {"text": "2 + 2 = ?", "answer": "4"}, 2: {"text": "HTTP status for success?", "answer": "200"}}

def public_questions():
    return [{"id": k, "text": q["text"]} for k, q in QUESTIONS.items()]

def get_question(qid):
    return QUESTIONS.get(qid)
