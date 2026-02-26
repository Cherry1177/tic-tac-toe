print("Welcome to Tic-Tac-Toe!")

class Board:
    def __init__(self):
        self.cells = [" "," "," "," "," "," "," "," "," "]

    def display(self):
        b = self.cells
        print()
        print(f" {b[0]} | {b[1]} | {b[2]} ")
        print("---+---+---")
        print(f" {b[3]} | {b[4]} | {b[5]} ")
        print("---+---+---")
        print(f" {b[6]} | {b[7]} | {b[8]} ")
    
    def place(self, position: int, symbol: str) -> bool:
        # position is 1..9 for humans
        if position < 1 or position > 9:
            raise ValueError("Position must be between 1 and 9.")

        idx = position - 1  # convert to 0..8

        if self.cells[idx] != " ":
            return False  # spot already taken

        self.cells[idx] = symbol
        return True

board = Board()
board.cells[0] = "X"
board.cells[1] = "O"
board.cells[2] = "X"
board.cells[4] = "X"
board.cells[6] = "O"
board.cells[8] = "O"
board.display()

board1 = Board()
board1.cells[0] = "1"
board1.cells[1] = "2"
board1.cells[2] = "3"
board1.cells[3] = "4"
board1.cells[4] = "5"
board1.cells[5] = "6"
board1.cells[6] = "7"
board1.cells[7] = "8"
board1.cells[8] = "9"
print("Positions guide:")
board1.display()

board = Board()
ok1 = board.place(5, "X")
ok2 = board.place(5, "X")
board.display()
print(f"First place ok? {ok1}")
print(f"Second place ok? {ok2}")

class Player:
    def __init__(self,name, mark):
        self.name = name
        self.mark = mark

        name = input(f"Enter name for Player {mark}: ").strip()

        if not name:
            self.name = f"Player {mark}"
        else:
            self.name = name

player1 = Player("Alice", "X")
player2 = Player("Bob", "O")

print(f"{player1.name} is {player1.mark} | {player2.name} is {player2.mark}")