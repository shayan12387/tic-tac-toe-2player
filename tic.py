
board = [
    "" , "" , "",
    "" , "" , "",
    "" , "" , "",
]


def print_board(board):
  print(board[0] , "|" , board[1] ,"|" , board[2])
  print("-------")
  print(board[3] , "|" , board[4] , "|" , board[5])
  print("-------")
  print(board[6] , "|" , board[7] , "|" , board[8])




def win_check(board): 

    winning_combinations = [
                [0, 1, 2],
                [3, 4, 5],
                [6, 7, 8],
                [0, 3, 6],
                [1, 4, 7],
                [2, 5, 8],
                [0, 4, 8],
                [2, 4, 6]
            ]
    for combo in winning_combinations:
            a, b, c = combo

            if board[a] == board[b] == board[c] != "":
    
             print(" player with the sigh" , board[a], "wins the game!")          

print_board(board)
while True : 
  
  
    while True :
        move = int(input("pick a postion to place your X ,  (0 to 8) :   ")) 
        if  board[move] == "" : 
            board[move] = "X"
            break
        else : print("this squares is occupied , pick another number ")
        continue
    print_board(board)
    win_check(board)
    while True :
        move = int(input("pick a postion to place your O ,  (0 to 8) :   ")) 
        if  board[move] == "" : 
            board[move] = "O"
            break
        else : print("this squares is occupied , pick another number ")
        continue
    print_board(board)
    win_check(board)

    
    
