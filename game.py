# tic_tac_toe.py
board = [' '] * 9
def show(): print("\n".join(["|".join(board[i:i+3]) for i in range(0, 9, 3)]))
player = 'X'
for _ in range(9):
    show()
    move = int(input(f"Player {player}, move (1–9): ")) - 1
    if board[move] != ' ': print("Invalid"); continue
    board[move] = player
    if any(all(board[j]==player for j in line) for line in [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]):
        show(); print(f"{player} wins!"); break
    player = 'O' if player == 'X' else 'X'
