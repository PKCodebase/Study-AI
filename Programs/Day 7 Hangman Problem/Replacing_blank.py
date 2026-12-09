import random

word_list = ["aardvark","baboon","camel"]
chosen_word=random.choice(word_list)
print(chosen_word)

placeholder = ""
word_length = len(chosen_word)

display = ""
for position in range(word_length):
    placeholder += "_"
print(placeholder)
    # print("this loop has run")



guess=input("Guess a letter: ").lower()
print(guess)


for letter in chosen_word:
    if letter == guess:
        display += letter
    else:
        display += "_"
print(display)
