import random

secret = random.randint(1,20)
attempts = 0
MAX_ATTEMPTS = 5

while attempts < MAX_ATTEMPTS:
    print("Guess a number between 1 and 20 :")
    guess = int(input())
    attempts+=1

    if guess > secret:
        print("your guess is too high")
    elif guess > secret:
        print("your guess is too low")
    else:
        print("Correct guess ! you took ",attempts,"attempts")
        break
else:
    print("You reached your maximum attempts !")