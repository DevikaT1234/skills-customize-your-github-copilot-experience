# 📘 Assignment: Games in Python

## 🎯 Objective

Build the classic Hangman word-guessing game using Python strings, loops, conditionals, user input, and random selection.

## 📝 Tasks

### 🛠️ Set Up the Game

#### Description
Initialize the game using the starter code and set up the secret word and game state.

#### Requirements
Completed program should:

- Randomly select a secret word from the provided word list
- Track the letters the player has guessed
- Track the number of incorrect guesses
- Define a maximum number of incorrect guesses

### 🛠️ Create the Guessing Loop

#### Description
Implement the main game loop that displays the player's progress and accepts letter guesses.

#### Requirements
Completed program should:

- Display the secret word with guessed letters revealed and unguessed letters shown as underscores
- Ask the player to enter a single letter
- Update the guessed letters after each valid guess
- Increase the incorrect guess count when a letter is not in the secret word
- Continue until the word is guessed or the player runs out of attempts

### 🛠️ Finish the Game

#### Description
Display a clear message that tells the player whether they won or lost.

#### Requirements
Completed program should:

- Display a win message when every letter in the secret word has been guessed
- Display the secret word and a lose message when the player exhausts the allowed incorrect guesses
