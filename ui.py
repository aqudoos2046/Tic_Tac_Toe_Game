# Yeh file GUI handle karegi (Tkinter based)
# Demonstrates OOP: Class, Object, Constructor, Methods, Interaction with game object

import tkinter as tk
from tkinter import font, messagebox
from game import TicTacToeGame, Move

class TicTacToeBoard(tk.Tk):
    def __init__(self, game):
        super().__init__()
        self.title("Tic-Tac-Toe Game")
        self._cells = {}  # Button to (row,col) mapping
        self._game = game

        # GUI elements create karna
        self._create_menu()
        self._create_board_display()
        self._create_board_grid()

    # Menu bar create
    def _create_menu(self):
        menu_bar = tk.Menu(self)
        self.config(menu=menu_bar)

        file_menu = tk.Menu(menu_bar)
        file_menu.add_command(label="Play Again", command=self.reset_board)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.quit)

        menu_bar.add_cascade(label="File", menu=file_menu)

    # Display label create
    def _create_board_display(self):
        frame = tk.Frame(self)
        frame.pack(fill=tk.X)

        self.display = tk.Label(
            frame,
            text="Ready?",
            font=font.Font(size=28, weight="bold")
        )
        self.display.pack()

    # Board grid buttons create
    def _create_board_grid(self):
        frame = tk.Frame(self)
        frame.pack()

        for row in range(self._game.board_size):
            for col in range(self._game.board_size):
                btn = tk.Button(
                    frame,
                    text="",
                    font=font.Font(size=36, weight="bold"),
                    width=3,
                    height=2
                )
                self._cells[btn] = (row, col)
                btn.bind("<Button-1>", self.play)  # Click event
                btn.grid(row=row, column=col, padx=5, pady=5)

    # Button click handle karna
    def play(self, event):
        btn = event.widget
        row, col = self._cells[btn]

        move = Move(row, col, self._game.current_player.label)

        if self._game.is_valid_move(move):
            # Button text update
            btn.config(text=move.label, fg=self._game.current_player.color)
            self._game.process_move(move)

            # Check winner
            if self._game.has_winner():
                self._highlight_cells()
                self.display.config(text="You Won!", fg=self._game.current_player.color)
                self.show_popup("You Won!")

            # Check tie
            elif self._game.is_tied():
                self.display.config(text="Game Tied!", fg="red")
                self.show_popup("It's a Tie!")

            # Next player's turn
            else:
                self._game.toggle_player()
                self.display.config(text=f"{self._game.current_player.label}'s Turn")

    # Highlight winner cells
    def _highlight_cells(self):
        for btn, pos in self._cells.items():
            if pos in self._game.winner_combo:
                btn.config(bg="red")

    # Popup message
    def show_popup(self, msg):
        ans = messagebox.askyesno("Game Over", msg + "\nPlay Again?")
        if ans:
            self.reset_board()
        else:
            self.quit()

    # Reset board GUI aur game
    def reset_board(self):
        self._game.reset_game()
        self.display.config(text="Ready?", fg="black")

        for btn in self._cells:
            btn.config(text="", fg="black", bg="SystemButtonFace")