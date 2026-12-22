import random 

min_int = 1
max_int = 6

max_scores = 50
max_chances = 10

scores = 0
chances = 0

while chances < max_chances and scores < max_scores:
    dice = random.randint(min_int,max_int)
    players = int(input("Roll the dice (1-6): "))
    scores = 0

    chances += 1
    
    if players < 1 or 6 < players:
        print("Invalid number! Try Again!")

    elif  players == dice:
        print("You scored 1 point !")
        scores +=1

    else:
        print("You Loose!")
        print("Dice number is: ",dice)

print("\nGame Over")
print("Your Score is: ",scores)
print("Your chances: ",chances)

if scores >= max_scores:
    print("You Got Maximum Scores !")
else:
    print("Maximum chances reached!")




        