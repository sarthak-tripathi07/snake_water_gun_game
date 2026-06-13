'''    In this game, you will be playing againt computer
     rules for the game are as follows:      
1 is for snake
-1 is for water
0 is for gun    '''

import random
computer = random.choice([1,-1,0])

youstr =input("Enter your choice: ")
youdict = {"s": 1, "w": -1, "g": 0}
reverse_dict = {1 :"Snake", -1 : "water", 0 : "gun"}

you = youdict[youstr]


print(f"Computer chose {reverse_dict[computer]}\nYou chose {reverse_dict[you]}")

if computer == you: 
    print ("\"oh-no!\", its a tie")

else:
    if computer == 1 and you == 0:
        print("you win!")
    elif computer == -1 and you == 1:
        print("you win!")
    elif computer == 0 and you == -1:
        print("you win!")
    elif computer == 1 and you == -1:
        print("you lose!")
    elif computer == -1 and you == 0:
        print("you lose!")
    elif computer == 0 and you == 1:
        print("you lose!")
    else: 
        print("invalid input")

              
          
          
        