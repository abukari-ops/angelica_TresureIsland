print("Welcome!")
name = input('Enter Your Name:')
print("Hello",name)
Age = input('Ener Your Age:')
print("Age",Age)
colour = input('What Is Your Favourite Colour?:')
animal = input('What Is Your Favourite animal?:')
#capitalize the first letters of colour and animal and add captin for it to look more like  a pirate name.
Pirate_name = f"Captin{colour.capitalize()}{animal.capitalize()}"
print(f"hey! your pirate name is:{Pirate_name}")
coins = int(input('How many Gold coins did you find?:'))
print("Gold Coins:" ,coins)
number_pirates = int(input('How many pirates are in the crew?:'))
share = coins/number_pirates
print(f"Each Pirate gets {share} gold coins.")
if share >= 15:
    print("Awesome! the pirates are happy")
else:
    print("Awww! the pirates are sad")
secret_number = 7
guess = int(input('Guess the secret number:'))
if guess == secret_number:
    print('Wow! You guessed the secret number! correct! ')
else:
    print("Sorry! you couldn't find the correct secret number")
word = input('enter a word that describes how you feel:')
for i in range(5):
    print(word)
inventory = ['sword','Compass','Map','Key','Latern']
print('treasure inventory:')
for items in inventory:
    print(items)
total_inventory =len(inventory)
print(total_inventory)
Age = int(input('Ener Your Age:'))
if Age >= 18:
    print('Enter')
else:
    print('Entry Denied')
Gold = int(input('how many gold coins do you have?:'))
Silver = int(input('how many silver coins do you have?:'))
total = Gold + Silver
Difference = Gold - Silver
Product = Gold * Silver
Division = Gold/ Silver
print(f"total coins:{total}")
print(f"difference:{Difference}")
print(f"Product:{Product}")
print(f"Division:{Division}")
Secret_number = 12
attempts = 0
print("bonus: Guess the secret number to unlock the legendary tresure!")
for attempt in range(0, 3):
    Guess = int(input(f"Attempt{attempts+1}:Enter your guess:"))
    if Guess == Secret_number:
        print("Wow! you unlocked the legendary tresure!")
        break
    elif Guess < Secret_number:
         print("Too low! Try again.")
         attempts = attempt +1;
    else:
         print("Too high! Try again.")
         attempts = attempt +1;
else:
    print(f"sorry!Unable to unlock legendary tresure! the secret number was{secret_number}")




