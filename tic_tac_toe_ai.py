import sys

'''board = {
    1: ' ',
    2: ' ',
    3: ' ',
    4: ' ',
    5: ' ',
    6: ' ',
    7: ' ',
    8: ' ',
    9: ' ' }'''

board = {i: ' ' for i in range(1, 10)} #creates the board template using lists


def printBoard(board): #prints the board template
  print(board[1] + '|' + board[2] + '|' + board[3])
  print('-+-+-')
  print(board[4] + '|' + board[5] + '|' + board[6])
  print('-+-+-')
  print(board[7] + '|' + board[8] + '|' + board[9])
  print("\n")




def spaceIsFree(position):
  if (board[position] == ' '):
    return True
  else:
    return False
    
''' return board[position] == " " ''' 

#print(spaceIsFree(1))


def checkDraw():  #checks if the board is full and no moves left.
  for key in board.keys():
    if board[key] == ' ':
      return False
  return True


def checkForWin():
  #checks rows mate
  if (board[1] == board[2] and board[1] == board[3] and board[1] != ' '):
    return True
  elif (board[4] == board[5] and board[4] == board[6] and board[4] != ' '):
    return True
  elif (board[7] == board[8] and board[7] == board[9] and board[7] != ' '):
    return True

  #checks column mate
  elif (board[1] == board[4] and board[1] == board[7] and board[1] != ' '):
    return True
  elif (board[2] == board[5] and board[2] == board[8] and board[2] != ' '):
    return True
  elif (board[3] == board[6] and board[3] == board[9] and board[3] != ' '):
    return True

  #checks diagonal mate
  elif (board[1] == board[5] and board[1] == board[9] and board[1] != ' '):
    return True
  elif (board[7] == board[5] and board[7] == board[3] and board[7] != ' '):
    return True
  else:
    return False


def checkWhichMarkWon(mark):
  #checks rows mate
  if (board[1] == board[2] and board[1] == board[3] and board[1] == mark):
    return True
  elif (board[4] == board[5] and board[4] == board[6] and board[4] == mark):
    return True
  elif (board[7] == board[8] and board[7] == board[9] and board[7] == mark):
    return True

  #checks column mate
  elif (board[1] == board[4] and board[1] == board[7] and board[1] == mark):
    return True
  elif (board[2] == board[5] and board[2] == board[8] and board[2] == mark):
    return True
  elif (board[3] == board[6] and board[3] == board[9] and board[3] == mark):
    return True

  #checks diagonal mate
  elif (board[1] == board[5] and board[1] == board[9] and board[1] == mark):
    return True
  elif (board[7] == board[5] and board[7] == board[3] and board[7] == mark):
    return True
  else:
    return False


def insertLetter(letter, position):
  if spaceIsFree(position):
    board[position] = letter
    printBoard(board)
    if (checkDraw()):
      print("Draw!")
      exit()

    if checkForWin():
      if letter == 'X':
        print("Bot wins!")
        exit()
      else:
        print("Player wins! ")
        exit()

  else:
    print("Can't insert there!")
    position = int(input("Enter new position: \n"))
    insertLetter(letter, position)
    return


''' initializing the symbols '''
player = 'O'
bot = 'X'


def playerMove():
  position = int(input("Enter the position for 'O': "))
  insertLetter(player, position)
  return


'''
determining the bot's move: 
compMove() --> this ensures that the bot makes the optimal move each turn.
- initialize 'bestScore' to a very low value and bestMove to 0 (just for initializing purposes)
- iterate through all empty positions on the board
- for each empty position , place the bot's mark ('x'), and call the minimax function with isMaximizing set to False.
- restore the board to its original state (bactrack)
-update 'bestScore' and 'bestMove' if the score returned by minimax is higher than bestScore
- insert the bot's mark('X') at 'bestMove'


'''

def compMove():
  bestScore = -1000
  bestMove = 0  # just initializing, (0 does not exists)

  for key in board.keys():
    if (board[key] == ' '):
      board[key] = bot
      score = minimax(board, 0, False)
      board[key] = ' '
      if (score > bestScore):
        bestScore = score
        bestMove = key
  insertLetter(bot, bestMove)
  return

'''minimax parameters :
# 'board'  = the current board state
# 'depth'  = the depth of the recursion tree
# isMaximizing = a boolean indicating its the maximizing player's turn

>> if isMaximizing is True (the bot's turn), 
--> the algorithm tries to maximize the score
 - initialize bestScore to a very low value (-1000)
 - iterate through all the possible moves: 
 - for each empty position, place the bot's mark('x').
 - recursively call 'minimax' with isMaximizing set to 'False' (player's turn) and increase the depth by 1
 - Restore the board to its original state (backtrack)
 - update 'bestScore' to the highest value returned from the recursive calls.
 - Return the 'bestScore'

>> if isMaximizing is False (the player's turn)
--> the algorithm tries to minimize the score:
 - initialize bestScore to a very high value (1000).
 - iterate through all possible moves:
 - for each empty position, place the player's mark ('O')
 - recursively call 'minimax' with isMaximizing set to 'True' (bot's turn) and increase the depth by 1
 - Restore the board to its original state (backtrack)
 - update 'bestScore' to the highest value returned from the recursive calls.
  - Return the 'bestScore'
'''


def minimax(board, depth, isMaximizing):
  if checkWhichMarkWon(bot):
    return 100 - depth
  elif checkWhichMarkWon(player):
    return depth - 100
  elif checkDraw():
    return 0


   #bot
  if isMaximizing: 
    bestScore = -1000

    for key in board.keys():
      if (board[key] == ' '):
        board[key] = bot
        score = minimax(board, depth + 1, False)
        board[key] = ' '
        if (score > bestScore):
          bestScore = score

    return bestScore

  #bot's opponent
  else:  
    bestScore = 1000
    for key in board.keys():
      if (board[key] == ' '):
        board[key] = player
        score = minimax(board, depth + 1, True)
        board[key] = ' '
        if (score < bestScore):
          bestScore = score
    return bestScore


def startGame():
  printBoard(board)
  while not checkForWin():
    playerMove()
    compMove()
  

'''def startGame():
  printBoard(board)
  while True:
   if checkForWin():
    break
   playerMove()
   if checkForWin():
    break
   compMove()
  return'''

'''def playAgain():
  response = input("Would you like to play again (yes/no) ").lower()
  if response == "yes":
    return True
  else : 
    print("Bye")
    return False'''

#main
'''while True:
 if not startGame():
   break
 if not playAgain():
   break'''
startGame()


