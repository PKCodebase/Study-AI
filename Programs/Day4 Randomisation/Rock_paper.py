import random
rock = "Rock"
paper = "Paper"
scissors = "Scissors"

game_images = [rock, paper, scissors]

user_choice = int(input("Enter type 0 rock, 1 for paper, 2 for scissors: "))
if user_choice >= 0 and user_choice <= 2:
    print(game_images[user_choice])
computer_choice = random.randint(0,2)
print ("computer chose: ")
print(game_images[computer_choice])
# print(f"Computer Choice {computer_choice}")
if user_choice >= 3 or user_choice < 0:
    print("Invalid number")
elif user_choice == 0 and computer_choice == 2:
    print("You win!")
elif computer_choice == 0 and user_choice == 0:
    print("You lose!")
elif computer_choice > user_choice:
    print("You lose!")
elif user_choice > computer_choice:
    print("You win!")
elif computer_choice == user_choice:
    print("Draw")

