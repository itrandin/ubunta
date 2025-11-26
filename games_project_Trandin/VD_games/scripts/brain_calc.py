# Импортируем движок и логику калькулятора
from VD_games.engine import run_game
from VD_games.games import calc

def main():
    run_game(calc) # Запускаем игру через движок

if __name__ == '__main__':
    main()
