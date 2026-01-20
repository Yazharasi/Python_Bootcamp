letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password?\n"))
nr_symbols = int(input(f"How many symbols would you like?\n"))
nr_numbers = int(input(f"How many numbers would you like?\n"))

#Easy route
import random
password = ""
for i in range(1,nr_letters+1):
    password += random.choice(letters)
for i in range(1,nr_symbols+1):
    password += random.choice(symbols)
for i in range(1,nr_numbers+1):
    password += random.choice(numbers)
print(password)


#Hard route but simple
shuffle_password = []
shuffle_password2 = ""
for i in range(1,nr_letters+1):
    shuffle_password.append(random.choice(letters))
for i in range(1,nr_symbols+1):
    shuffle_password.append(random.choice(symbols))
for i in range(1,nr_numbers+1):
    shuffle_password.append(random.choice(numbers))
random.shuffle(shuffle_password)
for password2 in shuffle_password:
    shuffle_password2 += password2
print(shuffle_password2)

#Hardest route
password_length = nr_letters+nr_symbols+nr_numbers
hard_password = ""
letter_ctr = 0
symbol_ctr = 0
number_ctr = 0
for i in range(1,password_length+1):
    index = random.randint(0,2)
    if index == 0:
        if letter_ctr < nr_letters:
            hard_password += random.choice(letters)
            letter_ctr += 1
        else:
            index = random.randint(1, 2)
    if index ==1:
        if symbol_ctr < nr_symbols:
            hard_password += random.choice(symbols)
            symbol_ctr += 1
        else:
            index = 2
    if index == 2:
        if number_ctr < nr_numbers:
            hard_password += random.choice(numbers)
            number_ctr += 1

print(hard_password)