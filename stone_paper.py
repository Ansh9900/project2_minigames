import random

def stone_paper():
    choices = ["stone","paper","scissors"]
    choice  = input("""enter your choice :stone ,paper, scissors""").lower()
    if choice not in choices:
        print("invalid input")
    computer = random.choice(choices)    
    print(f"cpu chosses :{computer}")
    if(choice == computer):
        print("tie")
    elif (choice == "stone" and computer == "scissors") or(choice == "paper" and computer == "stone") or (choice == "scissors" and computer == "paper"):
        print("You win")
    else:
        print("Computer wins!")

    




    # choices = ["stone", "paper", "scissors"]
    # user_choice = input("Enter your choice (stone, paper, scissors): ").lower()
    # if user_choice not in choices:
    #     print("Invalid choice. Please choose stone, paper, or scissors.")
    #     return
    # computer_choice = random.choice(choices)
    # print("Computer chose:", computer_choice)

    # if user_choice == computer_choice:
    #     print("It's a tie!")
    # elif (user_choice == "stone" and computer_choice == "scissors") or \
    #      (user_choice == "paper" and computer_choice == "stone") or \
    #      (user_choice == "scissors" and computer_choice == "paper"):
    #     print("You win!")
    # else:
    #     print("Computer wins!")







































