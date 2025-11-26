import random

# Описание правил
DESCRIPTION = 'What is the result of the expression?'

def generate_round():
    # Генерируем два числа и операцию
    num1 = random.randint(1, 20)
    num2 = random.randint(1, 20)
    operation = random.choice(['+', '-', '*']) # [cite: 32]

    # Формируем вопрос для вывода
    question = f"{num1} {operation} {num2}"

    # Вычисляем правильный ответ
    result = 0
    if operation == '+':
        result = num1 + num2
    elif operation == '-':
        result = num1 - num2
    elif operation == '*':
        result = num1 * num2

    # Возвращаем вопрос и ответ (ОБЯЗАТЕЛЬНО СТРОКОЙ!)
    return question, str(result)
