# checking if user input is odd number or even number
number = int(input("Enter any number of your choice:"))
if number % 2 == 0:
    print(number, "is even")
else:
    print(number, "is odd")
#checking if a student failed or passed
mark = float(input("Enter the marks you got for the Quiz:"))
if mark >= 50:
    print("Congrat! You pass the quiz")
else:
    print("Fail! Try harder next time.")
# Assigning grades according to what you you got
def calculate_grade(mark):
    if mark >= 80 and mark <= 100:
        return "A"
    elif mark >=70 and mark <= 79:
        return "B"
    elif mark >= 60 and mark <= 69:
        return "C"
    elif mark >= 50 and mark <= 59:
        return "D"
    else:
        return "F"
mark =int(input("Enter the mark you got for the quiz:"))
grade = calculate_grade(mark)
print("Your grade is" , grade)
# creating a category of age, depending on user input
def age_category(age):
    if age >= 0 and age <= 12:
        return "Child"
    elif age >= 13 and age <= 19:
        return "Teenager"
    elif age >= 20 and age <= 59:
        return "Adult"
    else:
        return "Senior"
age = int(input("Please enter your age:"))
category = age_category(age)
print("Depending on the age given you are:" ,category)
# Create add(), subtract(), multiply(), divide().
num1 = int(input("enter your first number:"))
num2 = int(input( "enter your second number:"))
operator = input("enter any operator(+,-,*,/) of your choice:")
if operator == "+":
    print(num1 + num2)
elif operator == "-":
    print(num1-num2)
elif operator == "*":
    print(num1 * num2)
else:
    print(num1 / num2)
# Create check_guess(secret_number, guess).
guess = int(input("Please enter your secret number:"))
if guess == 7:
    print("Congratulation!!!")
elif guess > 7:
    print("Too High!")
else:
    print("Too Low!")
# Create deposit(), withdraw(), and check_balance().
balance = 1000
def deposit(amount):
    global balance
    balance = balance + amount
    print(f"You deposited {amount} into your account.")
def withdraw(amount):
    global balance
    if amount > 1000:
        print("Sorry! You have insufficient account balance")
    else:
        balance = balance - amount
        print("You withdrew {amount} from your account.")
def check_balance():
    print(f"your balnce is MUR {balance}")
print("Welcome to the Royal Bank. You can deposit, withdraw and check balance.")
choice = input("What do you want to do? deposit/ withdraw/ check balance:")
if choice == "deposit":
    amount = int(input("enter the amount you want to deposit:"))
    deposit(amount)
elif choice == "withdraw":
    amount = int(input("enter the amount you want to withdraw:"))
    withdraw(amount)
elif choice == "check_balance":
    check_balance()
else:
    print("Invalid input.")
# creating a user log in and password
def login(username, password):
    if username == "admin" and password == "python123":
        print("login sucessful!")
    else:
        print("Acess denied!")
username = input("enter username:")
password = input("enter password:")
login(username, password)



