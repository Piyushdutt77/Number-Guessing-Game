import random

def generate_number():
    return random.randint(1, 100)

def check_guess(guess, number):
    if guess > number:
        return "Too high"
    elif guess < number:
        return "Too low"
    else:
        return "Correct"