import random

target = random.randint(1, 100)

while True:
    userChoice = input("guess the target or quit(Q): ")
    if(userChoice == "Q"):
        print("you quit the game")
        break

    userChoice = int(userChoice)
    if(userChoice == target):
        print("Sucsess : you guessed the number correctly")
        break
    elif(userChoice < target):
        print("your number was to low guess bigger no.:")
    elif(userChoice > target):
        print("your number was to high guess smaller no.:")



print("---- GAME OVER ----")

"""this is guess game in this it 
will pic random number between 1 to 100 
and user have to guess the number if user 
guess the number correctly it will print s
uccess message otherwise it will print 
message to guess bigger or smaller number"""