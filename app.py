from pathlib import Path
from bottle import TEMPLATE_PATH, get, post, request, run, template
from trivia import generate_questions, load_dinosaurs
BASE_DIR = Path(__file__).resolve().parent
VIEWS_DIR = BASE_DIR / "views"
TEMPLATE_PATH.insert(0, str(VIEWS_DIR))
current_questions = []

def grade_quiz(questions, form_data):
    results = []
    score = 0
    index = 0
    for question in questions:
        field_name = "q_" + str(index)
        user_answer = form_data.get(field_name, "")
        correct_answer = question["answer"]
        is_correct = user_answer == correct_answer
        if is_correct:
            score += 1
        results.append({
            "number": index + 1,
            "question": question["question"],
            "user_answer": user_answer,
            "correct_answer": correct_answer,
            "is_correct": is_correct
        })
        index += 1
    return score, results

@get("/")
@get("/quiz")
def show_quiz():
    global current_questions
    dinosaurs = load_dinosaurs()
    current_questions = generate_questions(dinosaurs)
    return template("quiz", questions=current_questions, results=None)

@post("/quiz")
def submit_quiz():
    score, results = grade_quiz(current_questions, request.forms)
    return template(
        "quiz",
        questions=current_questions,
        results=results,
        score=score,
        total=len(current_questions)
    )

if __name__ == "__main__":
    run(host="localhost", port=8080, debug=True)