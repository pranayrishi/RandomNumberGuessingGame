Here is a simple random number guessing game in Python:

```python
import random

def guess_the_number():
    number_to_guess = random.randint(1, 10)
    guess = None

    while guess != number_to_guess:
        guess = int(input("Guess a number between 1 and 10: "))
        if guess < number_to_guess:
            print("Too low!")
        elif guess > number_to_guess:
            print("Too high!")
    
    print("Congratulations! You guessed the number.")

if __name__ == "__main__":
    guess_the_number()
```

In this game, the computer will randomly select a number between 1 and 10. The player will then be asked to guess the number. If the player's guess is too low, the game will print "Too low!". If the player's guess is too high, the game will print "Too high!". The game continues until the player guesses the correct number, at which point the game will print "Congratulations! You guessed the number." and end.