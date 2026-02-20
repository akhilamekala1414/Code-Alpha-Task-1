import random

def hangman():
    words = ['python', 'programming', 'computer', 'algorithm', 'developer']
    secret_word = random.choice(words).lower()
    guessed_letters = []
    incorrect_guesses = 0
    max_incorrect = 6
    display_word = ['_' for _ in secret_word]
    
    print("=" * 40)
    print("         WELCOME TO HANGMAN!")
    print("=" * 40)
    print(f"The word has {len(secret_word)} letters.")
    
    while incorrect_guesses < max_incorrect:
        print("\n" + "=" * 30)
        print("Word: " + ' '.join(display_word))
        print(f"Incorrect guesses left: {max_incorrect - incorrect_guesses}")
        
        if guessed_letters:
            print(f"Guessed letters: {', '.join(sorted(guessed_letters))}")
        
        guess = input("\nGuess a letter: ").lower()
        
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
            continue
        
        if guess in guessed_letters:
            print(f"You already guessed '{guess}'. Try again.")
            continue
        
        guessed_letters.append(guess)
        
        if guess in secret_word:
            print(f"Good guess! '{guess}' is in the word.")
            
            for i, letter in enumerate(secret_word):
                if letter == guess:
                    display_word[i] = guess
        else:
            print(f"Sorry, '{guess}' is not in the word.")
            incorrect_guesses += 1
            
            print("\nHangman status:")
            stages = [
                "  +---+\n  |   |\n      |\n      |\n      |\n      |\n=========",
                "  +---+\n  |   |\n  O   |\n      |\n      |\n      |\n=========",
                "  +---+\n  |   |\n  O   |\n  |   |\n      |\n      |\n=========",
                "  +---+\n  |   |\n  O   |\n /|   |\n      |\n      |\n=========",
                "  +---+\n  |   |\n  O   |\n /|\\  |\n      |\n      |\n=========",
                "  +---+\n  |   |\n  O   |\n /|\\  |\n /    |\n      |\n=========",
                "  +---+\n  |   |\n  O   |\n /|\\  |\n / \\  |\n      |\n========="
            ]
            print(stages[incorrect_guesses])
        
        if '_' not in display_word:
            print("\n" + "=" * 30)
            print(f"🎉 CONGRATULATIONS! You guessed the word: {secret_word} 🎉")
            print("=" * 30)
            break
    
    if incorrect_guesses == max_incorrect:
        print("\n" + "=" * 30)
        print(f"💀 GAME OVER! The word was: {secret_word} 💀")
        print("=" * 30)
    
    play_again = input("\nDo you want to play again? (yes/no): ").lower()
    if play_again.startswith('y'):
        hangman()

if __name__ == "__main__":
    hangman()
