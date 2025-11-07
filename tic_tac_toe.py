#show board
#let board = [1, 2, 3]
board = [1, 2, 3, 4, 5, 6, 7, 8, 9]
player = 'X' #flag

#keypad display
def showBoard():
    print('Choose a spot')
    print(f'{board[0]}, {board[1]}, {board[2]}')
    print(f'{board[3]}, {board[4]}, {board[5]}')
    print(f'{board[6]}, {board[7]}, {board[8]}')

# showBoard()


#user input to update display
# print(f'Current player - {player}')
# userInput = input()
# board[int(userInput) - 1] = player

#switch player
# if player == 'X':
#     player = 'O'
# else:
#     player = 'X'




#ensure marked indexes aren't overtaken*

#winning/tie logic *

#show board
#prompt next move
#show updated board
#repeat until win or tie

for spot in board:
    # print(turn)
    showBoard()

    print(f'Current player - {player}')
    userInput = input()
    board[int(userInput) - 1] = player

    if player == 'X':
        player = 'O'
    else:
        player = 'X'


showBoard()