print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm? "))
bill = 0

if height >= 120:
    print("You can ride the rollercoaster")
    age = int(input("What is your age? "))
    if age < 12:
        bill = 5
    elif age < 18:
        bill = 7
    else:
        bill = 12
    want_photo = input("Would you like to take photo? type Y for Yes and N for No: ")
    if want_photo == "Y":
        bill += 5
    print(f"The final bill amount is ${bill}")
else:
    print("Sorry you have to grow taller before you can ride.")
