score = {'X': 0, 'O': 0} #must persist outside game loop

while True:
    board = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    player = 'X' #flag

    #keypad display
    def showBoard():
        print('--------')
        print(f'{board[0]}, {board[1]}, {board[2]}')
        print(f'{board[3]}, {board[4]}, {board[5]}')
        print(f'{board[6]}, {board[7]}, {board[8]}')
        print('--------')

    #winning/tie logic *
    #similar to chess. want this to be dynamic
    def checkWin(board, player):
        def checkLine(a, b, c):
            return board[a] == player and board[b] == player and board[c] == player

        #check each row
        for row in range(3):
            if(checkLine(row * 3, row * 3 + 1, row * 3 + 2)):
                print(f'== {player}\'s won! ==')
                showBoard()
                return True

        #check each col.
        for col in range(3):
            if(checkLine(col, col + 3, col + 6)):
                print(f'== {player}\'s won! ==')
                showBoard()
                return True

        #check both diagonals
        if checkLine(0, 4, 8) or checkLine(2, 4, 6):
            print(f'== {player}\'s won! ==')
            showBoard()
            return True

    turn = 0
    while turn < 9:
        #show board
        showBoard()

        #user input to update display
        print(f'Current player - {player}')
        userInput = input('Choose a spot (number):')
        print('------------------------')

        if not (userInput.isdigit() and 1 <= int(userInput) <= 9):
            print("** Invalid input. Enter a number between 1–9. **")
            continue

        #ensure marked indexes aren't overtaken*
        if board[int(userInput) - 1] == 'X' or board[int(userInput) - 1] == 'O':
            print("** That spot is already taken. Choose another one.** ")
            continue #need to give turn back

        board[int(userInput) - 1] = player

        if checkWin(board, player):
            score[player] += 1
            break

        turn += 1

        #switch player
        if player == 'X':
            player = 'O'
        else:
            player = 'X'

    else:
        print('== Tie! ==')
        showBoard()

    replay = input("Play again? (y/n): ").strip().lower()

    if replay != 'y':
        print(f"Final score:")
        print(f"X: {score['X']} win{'s' if score['X'] != 1 else ''}")
        print(f"O: {score['O']} win{'s' if score['O'] != 1 else ''}")
        break  #exit overall game loop