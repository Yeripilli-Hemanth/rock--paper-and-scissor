'''
1 for rock
-1 for paper
0 for scissor
'''

import random


while True:
    computer = random.choice([-1, 0, 1])
    youstr = int(input("Enter 1 for rock, -1 for paper, 0 for scissor, or 2 to quit: "))
    
    if youstr == 2:
        break
    
    youdict = {1: "rock", -1: "paper", 0: "scissor"}
    reversedict = {1: "rock", -1: "paper", 0: "scissor"}
    you = youdict[youstr]
    print(f"computer chose {reversedict[computer]} \nyou chose {you}")

    if (computer == youstr):
        print("draw")
    else:
        if (computer == -1 and youstr == 0):
            print("you win")
        elif (computer == 0 and youstr == 1):
            print("you win")
        elif (computer == 1 and youstr == -1):
            print("you win")
        elif (computer == 0 and youstr == -1):
            print("you lose")
        elif (computer == -1 and youstr == 1):
            print("you lose")
        elif (computer == 1 and youstr == 0):
            print("you lose")
        else:
            print("something went wrong")
