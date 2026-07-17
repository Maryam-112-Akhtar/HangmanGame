import random

words = ["python", "coding", "laptop", "science", "machine", "keyboard", "internet", "database", "algorithm", "function"]
word = random.choice(words)

guessed_letters = []
attempts = 6

display = ["_" for letter in word]

print(" ".join(display))

while attempts > 0 and "_" in display:
    print(f"\nWord: {' '.join(display)}")
    print(f"Attempts left: {attempts}")
    print(f"Guessed letters: {guessed_letters}")

    guess = input("Guess a letter: ").lower()

    if len(guess) != 1:
        print("Please enter only one letter!")
        continue
    elif guess in guessed_letters:
        print("Already guessed!")
    elif guess in word:
        guessed_letters.append(guess)
        for i, letter in enumerate(word):
            if letter == guess:
                display[i] = guess
        print("Correct!")
    else:
        guessed_letters.append(guess)
        attempts -= 1
        print(f"Wrong!")
        
if "_" not in display:
    
    print(f"\n You won! The word was: {word}")
else: 
    print(f"\n Game Over! The word was: {word}")