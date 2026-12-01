from words import wordle_words
import random

secret = random.choice(wordle_words)
guesses = 6

def check_word(secret, guess):
    returnstring = ""
    checked_chars = []
    for char in range(0, 5):
        if guess[char] not in checked_chars:
            if guess[char] == secret[char]:
                returnstring += "🟩"
                checked_chars.append(guess[char])
            elif guess[char] in secret:
                returnstring += "🟨"
                checked_chars.append(guess[char])
            else:
                returnstring += "⬜️"
                checked_chars.append(guess[char])

    return returnstring

        
while guesses > 0:
    guess = str(input("Gissa: "))
    guess = guess.strip().lower()
    if len(guess) != 5:
        guess = str(input("Gissa igen: "))
    guesses -= 1
    print(guess)
    print(check_word(secret, guess))


