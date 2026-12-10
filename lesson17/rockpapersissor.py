import random
userchoice= input(" Enter your choice- Rock, Paper, Scissors:").lower()
possibleaction= ["Rock", "Paper", "Scissors"]
computerchoice= random.choice(possibleaction).lower()
print(f"You chose {userchoice} and computer chose {computerchoice}")
if userchoice==computerchoice:
    print("It's a tie")
elif userchoice=="scissors":
    if computerchoice== "rock":
        print("Rock smashes scissors, you lose")
    else:
        print("Scissor cut paper, you win")
elif userchoice=="rock":
    if computerchoice=="paper":
        print("Paper covers rock, you lose")
    else:
        print("Rock smashes scissors, you win")
elif userchoice=="paper":
    if computerchoice=="scissors":
        print("Scissors cuts paper, you lose")
    else:
        print("Paper covers rock, you win")

    
