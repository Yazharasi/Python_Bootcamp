import random

# prints float values between 0.0 to 1.0
print(random.random())

# prints random integer between a range
print(random.randint(1,100))

# prints random float between a range
random_float = random.uniform(1,100)
print(random_float)
print(int(random_float))
print(round(random_float))
print(round(random_float,2))

coin_flip = random.randint(1,2)
if coin_flip ==1:
    print("Heads")
else:
    print("Tails")
