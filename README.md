# Guess The Number Game

## Overview

Guess The Number is a simple command-line Python game where the computer randomly selects a number between **1 and 100**. The player has to guess the correct number based on the hints provided by the program.

If the guessed number is lower than the target number, the program asks the player to guess a higher number. If the guessed number is higher than the target number, the program asks the player to guess a smaller number. The game continues until the correct number is guessed or the player chooses to quit.

---

## Features

- Random number generation between 1 and 100
- User-friendly command-line interface
- Hints after every incorrect guess
- Option to quit the game anytime by entering `Q`
- Displays a success message when the correct number is guessed

---

## Technologies Used

- Python
- Random Module

---

## Project Structure

```text
Guess_The_Number/
│
├── guess_the_number.py
├── README.md
├── requirements.txt
└── .gitignore
```

---

## How to Run the Project

### 1. Clone the Repository

```bash
git clone <repository-url>
```

### 2. Navigate to the Project Folder

```bash
cd Guess_The_Number
```

### 3. Run the Program

```bash
python guess_the_number.py
```

---

## Sample Output

```text
guess the target or quit(Q): 40
your number was too low, guess a bigger number.

guess the target or quit(Q): 80
your number was too high, guess a smaller number.

guess the target or quit(Q): 65
Success: You guessed the number correctly.

---- GAME OVER ----
```

---

## Future Improvements

- Count the total number of attempts
- Add difficulty levels (Easy, Medium, Hard)
- Validate invalid user input
- Allow the user to play multiple rounds
- Create a graphical user interface (GUI)

---

## Author

**Shreya Gupta**

Python Learner | Aspiring Data Scientist
