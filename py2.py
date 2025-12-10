#Number guessing game
import random
secret = random.randint(1, 100)
attempts = 0
while True:
    guess = int(input("Guess the number: "))
    attempts += 1
    if guess == secret:
        print(f"Correct! It took {attempts} attempts.")
        break
    elif guess < secret:
        print("Too low!")
    else:
        print("Too high!")