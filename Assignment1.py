import random
rng = random.Random()
number = rng.randrange(1,100)

guesses = 0
message = "Guess a number between 1 and 1000: "

while True:
    guess = int((input)(message))
    guesses += 1

    if guess > number:
        message = str(guess) + " is too high. Guess again: "

    elif guess < number:
        message = str(guess) + " is too low. Guess again: "
    else:
        print("Congratulations! You guessed the number in " + str(guesses) + " guesses! ")
        break
        
