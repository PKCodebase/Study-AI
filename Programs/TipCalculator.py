print("Welcome to Tip Calculator")
bill = float(input("What is total bill?" ))
tip = int(input("How much  tip you would like to give? 10 12 15 "))
split=int(input("How many people to split the bill? "))
tip_as_percent = tip/100
total_tip_amount = bill*tip_as_percent
total_bill = total_tip_amount+bill
bill_per_person = total_bill/split
final_amount = round(bill_per_person,2)
print(f"Your final bill is ${final_amount}")