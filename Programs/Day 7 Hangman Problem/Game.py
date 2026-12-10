import random
from hangman_words import word_list
lives  = 6

chosen_word= random.choice(word_list)
print(chosen_word)

placeholder = ""
word_length = len(chosen_word)
for position in range(word_length):
    placeholder += "_"
print("The word is "+placeholder)


game_over = False
correct_letters = []


while not game_over:
    print("***********************************<???>/6 LIVES LEFT****************************************")
    guess = input("Guess a letter: ").lower()

    display = ""

    for letter in chosen_word:
        if letter == guess:
            display += letter
            correct_letters.append(guess)
        elif letter  in correct_letters:
            display += letter
        else:
            display += "_"
        print("Word to guess is: "+display)