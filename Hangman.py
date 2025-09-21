import random

# Step 1: Predefined list of 5 words
word_list = ["apple", "table", "chair", "house", "robot"]

# Step 2: Randomly select one word
word_to_guess = random.choice(word_list)

# Step 3: Create variables to track game state
guessed_letters = []             # Letters the user has guessed
wrong_guesses = 0                # Count of incorrect guesses
max_wrong_guesses = 6            # Limit of wrong attempts

# Step 4: Create display for guessed word (e.g. _ _ _ _ _)
display_word = ["_" for _ in word_to_guess]

print("🎮 Welcome to Hangman!")
print("Guess the word one letter at a time.")
print("You have 6 chances to guess incorrectly.\n")

# Step 5: Game loop
while wrong_guesses < max_wrong_guesses and "_" in display_word:
    print("Word: ", " ".join(display_word))
    print("Guessed letters:", " ".join(guessed_letters))
    print(f"Wrong guesses left: {max_wrong_guesses - wrong_guesses}")

    # Step 6: Get input from player
    guess = input("Enter a letter: ").lower()

    # Input validation: single letter and not guessed before
    if len(guess) != 1 or not guess.isalpha():
        print("❌ Please enter a single alphabetic letter.\n")
        continue
    if guess in guessed_letters:
        print("⚠️ You've already guessed that letter.\n")
        continue

    # Add guess to guessed letters list
    guessed_letters.append(guess)

    # Step 7: Check if guessed letter is in the word
    if guess in word_to_guess:
        print("✅ Correct guess!\n")
        # Reveal the letter in the display_word
        for index, letter in enumerate(word_to_guess):
            if letter == guess:
                display_word[index] = guess
    else:
        print("❌ Wrong guess!\n")
        wrong_guesses += 1

# Step 8: Game result
if "_" not in display_word:
    print("🎉 Congratulations! You guessed the word:", word_to_guess)
else:
    print("💀 Game Over! The word was:", word_to_guess)
