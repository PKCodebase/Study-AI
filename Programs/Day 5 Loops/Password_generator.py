import random

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j',
           'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't',
           'u', 'v', 'w', 'x', 'y', 'z']

numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']

symbols = ['!', '"', '#', '$', '%', '&', "'", '(', ')', '+']

print("Welcome to the Password Generator!")

my_letter = int(input("How many letters would you like?\n"))
my_number = int(input("How many numbers would you like?\n"))
my_symbol = int(input("How many symbols would you like?\n"))

# password = ""
#
# for char in range(0, my_letter):
#     password += random.choice(letters)
#
# for char in range(0, my_number):
#     password += random.choice(numbers)
#
#
# for char in range(0, my_symbol):
#     password += random.choice(symbols)
#
# print(password)

password_list = []

for char in range(0, my_letter):
    password_list += random.choice(letters)

for char in range(0, my_number):
    password_list.append(random.choice(numbers))


for char in range(0, my_symbol):
    password_list += random.choice(symbols)

print(password_list)
random.shuffle(password_list)
print(password_list)

password = ""
for char in password_list:
    password += char
print(f"Your password is: ", {password})