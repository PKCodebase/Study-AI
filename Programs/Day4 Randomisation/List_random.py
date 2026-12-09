import random

friends = ["Ram","Mohan","Neha","Divya","Tannu","Simmy"]

# 1st option
print(random.choice(friends))

# 2nd option
random_index = random.randint(0,5)
print(friends[random_index])
