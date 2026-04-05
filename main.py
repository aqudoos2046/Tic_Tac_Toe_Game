# Program start point
# Demonstrates Object creation and interaction between GUI and game logic objects

from game import TicTacToeGame
from ui import TicTacToeBoard

def main():
    # Game logic object
    game = TicTacToeGame()
    # GUI object
    app = TicTacToeBoard(game)
    # Tkinter mainloop start
    app.mainloop()

if __name__ == "__main__":
    main()