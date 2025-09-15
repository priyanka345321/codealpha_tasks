import random

# list of words
words = ["apple", "tiger", "phone", "water", "green"]

# Pick a random word
word = random.choice(words)
guessed = ["_"] * len(word)   
tries = 6                     
used_letters = []             

print("🎮 Welcome to Hangman!")
print("Word:", " ".join(guessed))

# Game loop
while tries > 0 and "_" in guessed:
    guess = input("\nGuess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("⚠️ Enter a single letter only!")
        continue
    if guess in used_letters:
        print("❌ You already guessed that.")
        continue

    used_letters.append(guess)

    if guess in word:
        print("✅ Correct!")
        # Reveal correct letters
        for i, ch in enumerate(word):
            if ch == guess:
                guessed[i] = guess
    else:
        tries -= 1
        print(f"❌ Wrong! Tries left: {tries}")

    print("Word:", " ".join(guessed))
    print("Used:", ", ".join(used_letters))

# Final result
if "_" not in guessed:
    print("\n🎉 You won! The word was:", word)
else:
    print("\n💀 You lost! The word was:", word)
