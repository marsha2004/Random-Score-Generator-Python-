# a game that prints random numbers and gives a highscore
import random
def game():
    print("Game Start!")
    score=random.randint(0,100)
    print(f"Your Random Score is:{score}")
    with open("highscore.txt") as f:
        highscore=f.read()
    if(highscore!=""):
        highscore=int(highscore)
    else:
        highscore=0

    if (score>highscore):
        print("New High Score!")
        with open("highscore.txt","w") as f:
             f.write(str(score))
    


game()
    