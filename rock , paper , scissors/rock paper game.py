import random    # if you want to play play with computer you need to import this module 

def rock_paper_game(player1 , computer):
        if player1 == computer:
                return "game is draw"
        elif player1 == "rock" and computer == "scissors":
                return "player 1 winner"
        elif player1 == "scissors" and computer == "paper":
                return "player 1 winner"
        elif player1 == "paper" and computer == "rock":
                return "player 1 winner"
        else:
                return "computer winner"
        
        
while True:
     input1 = str(input(" Enter your choice (rock , paper , scissors): ")).lower().strip()

     if input1 not in ["rock" ,"paper" ,"scissors"]:
        print("Invalid choice")
        continue

     computer = random.choice(["rock" , "paper" , "scissors"]) 
     
     result = (rock_paper_game(input1,computer))
     print("Computer chose:", computer)
     print(result)
     
     contin = input(" Do you want to play (yes / no): ")
     if contin == "no":
             break