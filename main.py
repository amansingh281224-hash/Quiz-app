import random
import json
import os

SAVE_FILE = "save.json"
ROUNDS = 50
PER_ROUND = 15
TOTAL = ROUNDS * PER_ROUND


def create_questions():
    questions = []

    for a in range(1, 31):
        for b in range(1, 31):
            questions.append([f"{a} + {b} = ?", a + b])
            questions.append([f"{a} * {b} = ?", a * b])
            questions.append([f"{a+b} - {a} = ?", b])

    random.shuffle(questions)
    quiz = []

    for question, correct in questions[:TOTAL]:
        options = [correct]

        while len(options) < 4:
            wrong = correct + random.randint(-10, 10)
            if wrong >= 0 and wrong not in options:
                options.append(wrong)

        random.shuffle(options)
        quiz.append([question, options, correct])

    return quiz


def save_game(game):
    temp_file = SAVE_FILE + ".tmp"
    with open(temp_file, "w", encoding="utf-8") as f:
        json.dump(game, f)
    os.replace(temp_file, SAVE_FILE)


def new_game():
    game = {
        "quiz": create_questions(),
        "index": 0,
        "score": 0
    }
    save_game(game)
    return game


def load_game():
    if os.path.exists(SAVE_FILE):
        with open(SAVE_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return new_game()


def play_game():
    game = load_game()

    if game["index"] > 0:
        print("Saved game loaded!")

    while game["index"] < TOTAL:
        index = game["index"]
        round_number = index // PER_ROUND + 1
        number = index % PER_ROUND + 1

        question, options, correct = game["quiz"][index]

        print("\nRound:", round_number, "/", ROUNDS)
        print("Question:", number, "/", PER_ROUND)
        print(question)

        for letter, option in zip("ABCD", options):
            print(letter + ".", option)

        while True:
            answer = input("Your answer (A/B/C/D): ")
            answer = answer.strip().upper()
            if answer in ["A", "B", "C", "D"]:
                break
            print("Enter A, B, C or D.")

        if options["ABCD".index(answer)] == correct:
            print("Correct! +1 point")
            game["score"] += 1
        else:
            print("Wrong! Correct answer:", correct)

        game["index"] += 1
        save_game(game)

        if game["index"] % PER_ROUND == 0:
            print("\nRound", round_number, "completed!")
            print("Total score:", game["score"],
                  "/", game["index"])

            if game["index"] < TOTAL:
                input("Press Enter for next round...")

    print("\n===== GAME COMPLETED =====")
    print("Final score:", game["score"], "/", TOTAL)
    print("Accuracy:", round(game["score"] / TOTAL * 100, 2), "%")


while True:
    play_game()
    again = input("Start a new game? (Y/N): ").strip().upper()

    if again != "Y":
        print("Game Over!")
        break

    new_game()
