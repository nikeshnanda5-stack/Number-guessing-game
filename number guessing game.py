
import random
target_number = random.randint(0,100)

while True:
    guess = int(input("enter your guess:"))
    if guess == target_number:
        print("YOUR GUESS WAS CORRECT YIPEE")
    elif guess > target_number:
        print("WRONG , YOUR GUESS IS BIGEER THAN ACTUAL NUMBER")
    elif guess < target_number:
        print("WRONG,YOUR GUESS IS SMALLER THAN THE ACTUAL NUMBER")
    else:
        break


