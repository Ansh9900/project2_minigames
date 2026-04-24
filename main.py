from stone_paper import stone_paper
from dice_roll import dice_roll
def games():
    while True:
        print("1 stone-paper-scissors")
        print("2 dice roll game")
        print("3 to exit the game")
        choice = input("enter your choice")
        if(choice == "1"): stone_paper()
        elif(choice == "2"): dice_roll()
        elif(choice == "3") : break
        else : print("invalid choice")
games()