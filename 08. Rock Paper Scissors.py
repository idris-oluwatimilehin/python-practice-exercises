# Exercise: Rock Paper Scissors (Practice Python)
#
# A two-player Rock Paper Scissors game. Each player types their choice,
# the program says who won, then asks if they want to play again.


New_Game = "yes"
while New_Game == "yes":
    First_Player = input("PLAYER 1 \nDo You choose Rock, Paper or Scissors?: ").lower().strip()
    while True:
        if First_Player != "rock" and First_Player != "paper" and First_Player != "scissors":
            First_Player = input("PLAYER 1 \nDo You choose Rock, Paper or Scissors?: ").lower().strip()
        else:
            break
    Second_Player = input("PLAYER 2 \nDo You choose Rock, Paper or Scissors?: ").lower().strip()
    while True:
        if Second_Player != "rock" and Second_Player != "paper" and Second_Player != "scissors":
            Second_Player = input("PLAYER 2 \nDo You choose Rock, Paper or Scissors?: ").lower().strip()
        else:
            break

    if First_Player == "rock" and Second_Player == "scissors":
        print("Player 1 Wins ")
    elif First_Player == "scissors" and Second_Player == "paper":
        print("Player 1 Wins ")
    elif First_Player == "paper" and Second_Player == "rock":
        print("Player 1 Wins ")
    elif First_Player == "rock" and Second_Player == "paper":
        print("Player 2 Wins ")
    elif First_Player == "paper" and Second_Player == "scissors":
        print("Player 2 Wins ")
    elif First_Player == "scissors" and Second_Player == "rock":
        print("Player 2 Wins ")
    else:
        print("Its a Tie ")
    New_Game = input("Do you want to play a new game?( yes/no): ").lower().strip()
    while True :
        if New_Game == "no" :
            break
        elif  New_Game == "yes" :
            break
        else:
            New_Game = input("Do you want to play a new game?( yes/no): ").lower().strip()
