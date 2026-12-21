import json
import random
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent / "dinosaurs.json"
def load_dinosaurs():
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        dinosaurs = json.load(file)

    return dinosaurs

def create_value_question(dinosaurs, field, question_type, question_text):
    valid_dinosaurs = []
    for dinosaur in dinosaurs:
        if dinosaur.get(field):
            valid_dinosaurs.append(dinosaur)
    if len(valid_dinosaurs) < 4:
        return None
    selected = random.choice(valid_dinosaurs)
    correct_answer = selected[field]
    wrong_answers = []
    for dinosaur in valid_dinosaurs:
        value = dinosaur[field]
        if value != correct_answer:
            if value not in wrong_answers:
                wrong_answers.append(value)
    if len(wrong_answers) < 3:
        return None
    options = random.sample(wrong_answers, 3)
    options.append(correct_answer)
    random.shuffle(options)
    question = {
        "type": question_type,
        "question": question_text.format(name=selected["name"]),
        "options": options,
        "answer": correct_answer
    }
    return question

def create_location_question(dinosaurs):
    return create_value_question(
        dinosaurs,
        "Found in",
        "location",
        "Where was {name} found?"
    )

def create_diet_question(dinosaurs):
    valid_dinosaurs = []
    for dinosaur in dinosaurs:
        if dinosaur.get("Diet"):
            valid_dinosaurs.append(dinosaur)
    if len(valid_dinosaurs) < 4:
        return None
    diets = []
    for dinosaur in valid_dinosaurs:
        diet = dinosaur["Diet"]
        if diet not in diets:
            diets.append(diet)
    random.shuffle(diets)
    for diet in diets:
        correct_dinosaurs = []
        wrong_dinosaurs = []
        for dinosaur in valid_dinosaurs:
            if dinosaur["Diet"] == diet:
                correct_dinosaurs.append(dinosaur)
            else:
                wrong_dinosaurs.append(dinosaur)
        if len(correct_dinosaurs) > 0 and len(wrong_dinosaurs) >= 3:
            selected = random.choice(correct_dinosaurs)
            wrong_options = random.sample(wrong_dinosaurs, 3)
            options = []
            for dinosaur in wrong_options:
                options.append(dinosaur["name"])

            options.append(selected["name"])
            random.shuffle(options)
            question = {
                "type": "diet",
                "question": "Which dinosaur was " + diet + "?",
                "options": options,
                "answer": selected["name"]
            }
            return question
    return None


def create_type_question(dinosaurs):
    return create_value_question(
        dinosaurs,
        "Type of dinosaur",
        "type",
        "What type of dinosaur was {name}?"
    )

def create_period_question(dinosaurs):
    return create_value_question(
        dinosaurs,
        "When it lived",
        "period",
        "When did {name} live?"
    )

def create_meaning_question(dinosaurs):
    return create_value_question(
        dinosaurs,
        "Name meaning",
        "meaning",
        "What does the name {name} mean?"
    )

def create_pronunciation_question(dinosaurs):
    return create_value_question(
        dinosaurs,
        "Pronunciation",
        "pronunciation",
        "How is {name} pronounced?"
    )

def create_weight_question(dinosaurs):
    return create_value_question(
        dinosaurs,
        "Weight",
        "weight",
        "How much did {name} weigh?"
    )

def create_movement_question(dinosaurs):
    return create_value_question(
        dinosaurs,
        "How it moved",
        "movement",
        "How did {name} move?"
    )

def generate_questions(dinosaurs):
    question_functions = [
        create_location_question,
        create_diet_question,
        create_type_question,
        create_period_question,
        create_meaning_question,
        create_pronunciation_question,
        create_weight_question,
        create_movement_question
    ]
    random.shuffle(question_functions)
    questions = []
    for function in question_functions:
        question = function(dinosaurs)
        if question is not None:
            questions.append(question)

        if len(questions) == 5:
            break
    return questions

def main():
    dinosaurs = load_dinosaurs()
    print("Total dinosaurs:", len(dinosaurs))
    questions = generate_questions(dinosaurs)
    print("\nDinosaur Quiz")
    number = 1
    for question in questions:
        print("\nQuestion", number)
        print(question["question"])
        option_number = 1
        for option in question["options"]:
            print(str(option_number) + ".", option)
            option_number += 1
        print("Correct answer:", question["answer"])
        number += 1
    print("\nTotal questions generated:", len(questions))


if __name__ == "__main__":
    main()
