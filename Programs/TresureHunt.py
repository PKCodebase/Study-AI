
print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")

choice1 = input('You are at a crossroad. Where do you want to go? Type "left" or "right": ').lower()

if choice1 == "left":
    choice2 = input('You have reached a lake. Type "swim" or "wait": ').lower()

    if choice2 == "wait":
        choice3 = input('You arrived at a house with 3 doors. Which door? "Red", "Blue" or "Yellow": ').lower()

        if choice3 == "yellow":
            print("You Win!")
        elif choice3 == "red":
            print("Burned by fire. Game Over.")
        elif choice3 == "blue":
            print("Eaten by beasts. Game Over.")
        else:
            print("Game Over.")

    else:
        print("Attacked by trout. Game Over.")

else:
    print("Fall into a hole. Game Over.")
