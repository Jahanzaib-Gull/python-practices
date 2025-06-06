import random

def game():
    print("Print you are playing the game...")
    score=random.randint(1,70)
    with open("score.txt") as f:
        hiscore=f.read()
        
        if(hiscore!=""):
            hiscore=int(hiscore)
        else:
            hiscore=0
            
    print(f"your score: {score}")
    
    if(score>hiscore):
        with open("score.txt","w") as f:
            f.write(str(score))
            
    return score

game()