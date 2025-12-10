# preset board 
board = [[7, 0, 2, 0, 5, 0, 6, 0, 0],
         [0, 0, 0, 0, 0, 3, 0, 0, 0],
         [1, 0, 0, 0, 0, 9, 5, 0, 0],
         [8, 0, 0, 0, 0, 0, 0, 9, 0],
         [0, 4, 3, 0, 0, 0, 7, 5, 0],
         [0, 9, 0, 0, 0, 0, 0, 0, 8],
         [0, 0, 9, 7, 0, 0, 0, 0, 5],
         [0, 0, 0, 2, 0, 0, 0, 0, 0],
         [0, 0, 7, 0, 4, 0, 2, 0, 3]]

GRID_SIZE = 9

def printBoard(board):
    for row in range(0, GRID_SIZE, 1):
        if(row % 3 == 0 and row != 0):
            print("-----------")
        for col in range(0, GRID_SIZE, 1):
            if(col % 3 == 0 and col != 0):
                print("|", end= "")
            print(board[row][col], end= "")
        print()

printBoard(board)

def numberInRow(board, number, row):
    for i in range(0, GRID_SIZE, 1):
        if(board[row][i] == number):
            return True
    return False

def numberInCol(board, number, col):
    for i in range(0, GRID_SIZE, 1):
        if(board[i][col] == number):
            return True
    return False

def numberInBox(board, number, row, col):
    localBoxRow = row - row % 3
    localBoxCol = col - col % 3
    for i in range(localBoxRow, localBoxRow + 3, 1):
        for j in range(localBoxCol, localBoxCol + 3, 1):
            if (board[i][j] == number):
                return True
    return False

def isValid(board, number, row, col):
    return not numberInRow(board, number, row) and not numberInCol(board, number, col) and not numberInBox(board, number, row, col)

def solveBoard(board):
    for row in range(0, GRID_SIZE, 1):
        for col in range(0, GRID_SIZE, 1):
            if(board[row][col] == 0):
                for numToTry in range(1, GRID_SIZE + 1, 1):
                    if(isValid(board, numToTry, row, col)):
                        board[row][col] = numToTry
                        
                        if(solveBoard(board)):
                            return True
                        else:
                            board[row][col] = 0
                return False
    return True

if(solveBoard(board)):
    print("\nSolved Successfully")
else:
    print("\nUnsolvable Board")

printBoard(board)