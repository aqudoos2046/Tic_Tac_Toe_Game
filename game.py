# Yeh file sirf game logic handle karegi (GUI se independent)
# OOP concepts: Classes, Objects, Constructors, Methods, Encapsulation

from itertools import cycle
from typing import NamedTuple

# Player ka data structure
class Player(NamedTuple):
    label: str  # 'X' ya 'O'
    color: str  # Button ka text color

# Move ka data structure
class Move(NamedTuple):
    row: int
    col: int
    label: str = ""  # Default empty, move jab ho tab 'X' ya 'O' fill hoga

# Board ki default size
BOARD_SIZE = 3

# Default players: X aur O
DEFAULT_PLAYERS = (
    Player(label="X", color="blue"),
    Player(label="O", color="green"),
)

# TicTacToe game logic class
class TicTacToeGame:
    def __init__(self, players=DEFAULT_PLAYERS, board_size=BOARD_SIZE):
        self.players_list = players
        self._players = cycle(players)  # Cycle for switching turns automatically
        self.board_size = board_size
        self.current_player = next(self._players)  # First player
        self.winner_combo = []  # Winning cells ka list
        self._current_moves = []  # Board pe current moves
        self._has_winner = False  # Flag winner ke liye
        self._winning_combos = []  # Possible winning combinations
        self._setup_board()

    # Board setup and initial moves
    def _setup_board(self):
        self._current_moves = [
            [Move(row, col) for col in range(self.board_size)]
            for row in range(self.board_size)
        ]
        self._winning_combos = self._get_winning_combos()

    # Winning combinations generate karna
    def _get_winning_combos(self):
        # Rows
        rows = [[(r, c) for c in range(self.board_size)] for r in range(self.board_size)]
        # Columns
        cols = [[(r, c) for r in range(self.board_size)] for c in range(self.board_size)]
        # Diagonal top-left to bottom-right
        diag1 = [(i, i) for i in range(self.board_size)]
        # Diagonal top-right to bottom-left
        diag2 = [(i, self.board_size - i - 1) for i in range(self.board_size)]
        return rows + cols + [diag1, diag2]

    # Player toggle karna
    def toggle_player(self):
        self.current_player = next(self._players)

    # Check if move valid hai ya nahi
    def is_valid_move(self, move):
        row, col = move.row, move.col
        return (not self._has_winner) and (self._current_moves[row][col].label == "")

    # Move process karna aur winner check karna
    def process_move(self, move):
        row, col = move.row, move.col
        self._current_moves[row][col] = move

        for combo in self._winning_combos:
            results = [self._current_moves[r][c].label for r, c in combo]
            if len(set(results)) == 1 and "" not in results:
                self._has_winner = True
                self.winner_combo = combo
                break

    # Winner check
    def has_winner(self):
        return self._has_winner

    # Tie check
    def is_tied(self):
        return (not self._has_winner) and all(
            move.label for row in self._current_moves for move in row
        )

    # Game reset karna
    def reset_game(self):
        self._players = cycle(self.players_list)
        self.current_player = next(self._players)

        for row in range(self.board_size):
            for col in range(self.board_size):
                self._current_moves[row][col] = Move(row, col)

        self._has_winner = False
        self.winner_combo = []