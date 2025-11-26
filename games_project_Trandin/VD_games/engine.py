import prompt

def run_game(game):
    # 1. Приветствие (общее для всех)
    print("Welcome to the VD Games!")
    name = prompt.string("May I have your name? ")
    print(f"Hello, {name}!")

    # 2. Выводим правила конкретной игры
    print(game.DESCRIPTION)

    # 3. Цикл на 3 раунда [cite: 55]
    rounds_count = 0
    while rounds_count < 3:
        # Просим игру дать нам вопрос и правильный ответ
        question, correct_answer = game.generate_round()

        print(f"Question: {question}")
        user_answer = prompt.string("Your answer: ")

        # Сравниваем
        if user_answer == correct_answer:
            print("Correct!")
            rounds_count += 1
        else:
            print(f"'{user_answer}' is wrong answer ;(. Correct answer was '{correct_answer}'.")
            print(f"Let's try again, {name}!")
            return # Завершаем игру при ошибке [cite: 34, 37-38]

    # 4. Победа
    print(f"Congratulations, {name}!")
