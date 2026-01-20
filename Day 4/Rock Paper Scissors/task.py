import random

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
choices = [rock, paper, scissors]
user_choice = int(input("What do you choose? Type 0 for Rock, 1 for Paper, 2 for Scissors:\n"))

if not (0 <= user_choice <= 2):
    user_choice = int(input("You have entered an incorrect choice, What do you choose? Type 0 for Rock, "
                            "1 for Paper, 2 for Scissors:\n"))
print(choices[user_choice])

print("Computer chose:")
comp_choice = random.randint(0,2)
print(choices[comp_choice])

if user_choice == 0 and comp_choice == 2:
    print("You win!")

elif user_choice == 2 and comp_choice == 0:
    print("You lose!")

elif user_choice < comp_choice:
    print("You lose!")

elif user_choice > comp_choice:
    print("You win!")

else:
    print("It's a tie!")
