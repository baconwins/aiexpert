import random
computernum=random.randint(0,10)
starting= True
while starting:
    usernum=int(input("Try guessing a number between 1 and 9"))
    if usernum==computernum:
        print("You guessed it right!")
        break
    else:
        print("Continue guessing")