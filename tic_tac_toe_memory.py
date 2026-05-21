import tkinter as tk
from tkinter import messagebox
import random


class TicTacToeMemory:
    def __init__(self, root):
        self.root = root
        self.root.title("Крестики-Нолики: Ограниченная память")
        self.root.resizable(False, False)

        # Режим игры: 'pvp' (1 на 1) или 'ai' (с ботом)
        self.game_mode = None
        self.is_ai_thinking = False  # Блокировка кликов, пока ходит бот

        # Логика игры
        self.current_player = 'X'
        self.history = {'X': [], 'O': []}
        self.buttons = []

        # Сначала показываем меню выбора режима
        self.create_menu()

    def create_menu(self):
        # Контейнер для меню
        self.menu_frame = tk.Frame(self.root, padx=20, pady=20)
        self.menu_frame.pack()

        title_label = tk.Label(
            self.menu_frame,
            text="Крестики-Нолики\nОграниченная память",
            font=("Arial", 16, "bold"),
            pady=10
        )
        title_label.pack()

        # Кнопка игры 1 на 1
        pvp_btn = tk.Button(
            self.menu_frame,
            text="Играть 1 на 1",
            font=("Arial", 12),
            width=20,
            height=2,
            command=lambda: self.start_game('pvp')
        )
        pvp_btn.pack(pady=5)

        # Кнопка игры с ботом
        ai_btn = tk.Button(
            self.menu_frame,
            text="Играть с ботом",
            font=("Arial", 12),
            width=20,
            height=2,
            command=lambda: self.start_game('ai')
        )
        ai_btn.pack(pady=5)

    def start_game(self, mode):
        self.game_mode = mode
        # Прячем меню
        self.menu_frame.pack_forget()
        # Прорисовываем игровое поле
        self.create_widgets()

    def create_widgets(self):
        # Верхняя панель со статусом
        self.status_label = tk.Label(
            self.root,
            text="Ход игрока: X",
            font=("Arial", 14, "bold"),
            pady=10
        )
        self.status_label.pack()

        # Контейнер для игрового поля 3х3
        self.board_frame = tk.Frame(self.root)
        self.board_frame.pack(padx=10, pady=10)

        for i in range(9):
            btn = tk.Button(
                self.board_frame,
                text="",
                font=("Arial", 24, "bold"),
                width=5,
                height=2,
                command=lambda idx=i: self.on_click(idx)
            )
            row = i // 3
            col = i % 3
            btn.grid(row=row, column=col, padx=3, pady=3)
            self.buttons.append(btn)

    def on_click(self, idx):
        # Игнорируем клик, если ячейка занята или сейчас думает бот
        if self.buttons[idx]['text'] != "" or self.is_ai_thinking:
            return

        # Ход человека
        self.execute_move(idx)

        # Если игра продолжается и выбран режим с ботом, запускаем его ход
        if self.game_mode == 'ai' and self.current_player == 'O':
            self.is_ai_thinking = True
            # Задержка 500 миллисекунд (0.5 секунды) для реалистичности
            self.root.after(500, self.make_ai_move)

    def make_ai_move(self):
        # Находим все пустые ячейки на поле
        empty_indices = [i for i, btn in enumerate(self.buttons) if btn['text'] == ""]

        if empty_indices:
            random_idx = random.choice(empty_indices)
            self.execute_move(random_idx)

        self.is_ai_thinking = False

    def execute_move(self, idx):
        # Если у текущего игрока уже есть 3 фигуры, удаляем самую старую
        if len(self.history[self.current_player]) == 3:
            oldest_idx = self.history[self.current_player].pop(0)
            self.buttons[oldest_idx].config(text="", bg="SystemButtonFace", fg="black")

        # Ставим новую фигуру
        color = "#e74c3c" if self.current_player == 'X' else "#3498db"
        self.buttons[idx].config(text=self.current_player, fg=color)
        self.history[self.current_player].append(idx)

        # Проверяем победу
        if self.check_win(self.current_player):
            self.highlight_fading_moves()
            messagebox.showinfo("Победа!", f"Игрок {self.current_player} победил! 🎉")
            self.reset_to_menu()
            return

        # Смена игрока
        self.current_player = 'O' if self.current_player == 'X' else 'X'

        # Меняем текст статуса в зависимости от режима
        if self.game_mode == 'ai' and self.current_player == 'O':
            self.status_label.config(text="Бот думает...")
        else:
            self.status_label.config(text=f"Ход игрока: {self.current_player}")

        self.highlight_fading_moves()

    def highlight_fading_moves(self):
        for player, indices in self.history.items():
            color = "#e74c3c" if player == 'X' else "#3498db"
            for i, idx in enumerate(indices):
                if i == 0 and len(indices) == 3:
                    self.buttons[idx].config(fg="#95a5a6")  # Блеклый цвет для исчезающего ходя
                else:
                    self.buttons[idx].config(fg=color)

    def check_win(self, player):
        win_lines = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],
            [0, 3, 6], [1, 4, 7], [2, 5, 8],
            [0, 4, 8], [2, 4, 6]
        ]
        for line in win_lines:
            if (self.buttons[line[0]]['text'] == player and
                    self.buttons[line[1]]['text'] == player and
                    self.buttons[line[2]]['text'] == player):
                return True
        return False

    def reset_to_menu(self):
        # Удаляем игровое поле и статус с экрана
        self.status_label.destroy()
        self.board_frame.destroy()

        # Сбрасываем внутренние переменные
        self.current_player = 'X'
        self.history = {'X': [], 'O': []}
        self.buttons = []
        self.is_ai_thinking = False

        # Возвращаем меню выбора режима
        self.create_menu()


if __name__ == "__main__":
    root = tk.Tk()
    app = TicTacToeMemory(root)
    root.mainloop()