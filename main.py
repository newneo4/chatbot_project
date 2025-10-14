from features.tic_tac_toe import TicTacToe
from features.chat import clean_text, split_by_connectors, find_best_match
from features.birthdays import check_birthday
from features.aritmetic_function import aritmetic_function
from features.regresion_chat import process_function as process_regression
from features.automata import FluidAutomataTk
from features.grafos import Grafos

words = {}
with open("data/words.txt", "r", encoding="utf-8") as f:
    for line in f:
        if ":" in line:
            k, v = line.strip().split(":", 1)
            words[k.strip()] = v.strip()

tictactoe = TicTacToe()

while True:
    word = input("Ingresa una palabra: ").lower().strip()
    if word == "adios":
        break

    if word.startswith("camino"):
        try:
            filas = int(input("Número de filas: "))
            cols = int(input("Número de columnas: "))

            print("Ingresa la matriz fila por fila, usando 0 para libre y 1 para obstáculo, separados por comas:")
            matriz = []
            for i in range(filas):
                fila_str = input(f"Fila {i + 1}: ")
                fila = [int(x) for x in fila_str.replace(",", " ").split()]
                if len(fila) != cols:
                    raise ValueError("Número de columnas incorrecto")
                matriz.append(fila)

            start_f = int(input("Fila inicio: "))
            start_c = int(input("Columna inicio: "))
            end_f = int(input("Fila fin: "))
            end_c = int(input("Columna fin: "))
            start = (start_f, start_c)
            end = (end_f, end_c)

            pf = Grafos(matriz, cell_size=50)
            pf.bfs(start, end)
            pf.run()

        except Exception as e:
            print("Error al crear el camino:", e)
        continue

    if word.startswith("simular"):
        try:
            sim = FluidAutomataTk(width=80, height=50, cell_size=8)
            sim.run()
        except Exception as e:
            print("Error al iniciar el simulador:", e)
        continue

    if word.startswith(("crear ", "agregar ", "calcular ")):
        process_regression(word)
        continue

    if "(" in word and ")" in word:
        result = aritmetic_function(word)
        print(f"Resultado: {result}")
        continue

    if word.startswith("jugar"):
        if not tictactoe.active:
            tictactoe.reset()
            print("Iniciamos TicTacToe! Tú eres X, yo soy O.")
            tictactoe.print_board()
        else:
            try:
                pos = int(word.split()[1]) - 1
                if tictactoe.player_move(pos):
                    if tictactoe.check_winner("X"):
                        tictactoe.print_board()
                        print("¡Ganaste!")
                        tictactoe.active = False
                        continue
                    tictactoe.bot_turn()
                    tictactoe.print_board()
                    if tictactoe.check_winner("O"):
                        print("He ganado")
                        tictactoe.active = False
                        continue
                    if " " not in tictactoe.board:
                        print("Empate.")
                        tictactoe.active = False
                else:
                    print("Movimiento inválido. Usa un número del 1 al 9 en una casilla libre.")
            except Exception:
                print("Formato inválido. Usa: jugar <número del 1 al 9>")
        continue

    if check_birthday(word):
        continue

    cleaned = clean_text(word)
    parts = split_by_connectors(cleaned)
    responses = []
    for part in parts:
        if part in words:
            responses.append(words[part])
        else:
            responses.append(find_best_match(part, words))
    print(" | ".join(responses))

with open("data/words.txt", "w", encoding="utf-8") as f:
    for k, v in words.items():
        f.write(f"{k}:{v}\n")
