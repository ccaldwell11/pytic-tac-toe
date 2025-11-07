board = [1, 2, 3, 4, 5, 6, 7, 8, 9]
player = 'X' #flag

#keypad display
def showBoard():
    print('Choose a spot')
    print(f'{board[0]}, {board[1]}, {board[2]}')
    print(f'{board[3]}, {board[4]}, {board[5]}')
    print(f'{board[6]}, {board[7]}, {board[8]}')

#winning/tie logic *
#similar to chess. want this to be dynamic - 8:47pm
def checkWin(board, player):
    def checkLine(a, b, c):
        return board[a] == player and board[b] == player and board[c] == player

    #check each row
    # 0 | 0 1 2 (0 * 3, (0*3) + 1, (0*3) + 2) row * 3, row * 
    # 1 | 3 4 5 (1 * 3, (1*3) + 1 + 3, 1 + 2 )
    # 2 | 6 7 8 (2 * 3, (2*3) + 1 )
    for row in range(3):
        if(checkLine(row * 3, row * 3 + 1, row * 3 + 2)):
            print(f'=={player}\'s won!==')
            return True

    for col in range(3):
        if(checkLine(col, col + 3, col + 6)):
            print(f'=={player}\'s won!==')
            return True

    # for diag
    if checkLine(0, 4, 8) or checkLine(2, 4, 6):
        print(f'=={player}\'s won!==')
        return True

    #check each col.

    #check diags.





#show board
#prompt next move
#show updated board
#repeat until win or tie

for spot in board:
    #show board
    showBoard()

    #user input to update display
    print(f'Current player - {player}')
    userInput = input()

    #ensure marked indexes aren't overtaken*
    if board[int(userInput) - 1] == 'X' or board[int(userInput) - 1] == 'O':
        print("That spot is already taken. Choose another one.")
        continue #!

    board[int(userInput) - 1] = player

    if checkWin(board, player): break

    #switch player
    if player == 'X':
        player = 'O'
    else:
        player = 'X'


# showBoard()