
bill = 0

s_size_pizza = 15
m_size_pizza = 20
l_size_pizza = 25

paperoni_price = 3
cheese_price = 2

print("Welcome to the Pizza Order!")

size = input("Enter the size of the pizza: S, M, L: ")
paperoni = input("Do you want pepperoni? Y or N: ")
extra_cheese = input("Do you want extra cheese? Y or N: ")

if size == "S":
    bill = s_size_pizza
elif size == "M":
    bill = m_size_pizza
else:
    bill = l_size_pizza

if paperoni == "Y":
    if size == "S":
        bill += paperoni_price
    else:
        bill += paperoni_price

if extra_cheese == "Y":
    bill += cheese_price

print("Your bill is $" + str(bill))
