from utils import generate_number, check_guess

print("Number Guessing Game")
print("Guess a number between 1 and 100")

number = generate_number()
attempts = 0

while True:
    guess = int(input("Enter your guess: "))
    attempts += 1

    result = check_guess(guess, number)
    print(result)

    if result == "Correct":
        print("You guessed it in", attempts, "attempts")
        break