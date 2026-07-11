# 🎯 Number Guess Game

A simple command-line Number Guess Game built with Python. The player chooses the maximum range, and the computer randomly selects a number within that range. The goal is to guess the correct number with the help of hints.

## 📌 Features

- 🎲 Random number generation
- 🔢 User-defined number range
- 📈 Displays "Guess is greater" if the guess is too high
- 📉 Displays "Guess is smaller" if the guess is too low
- ✅ Detects the correct guess
- 📊 Counts the total number of guesses

## 🛠️ Technologies Used

- Python 3
- Random Module

## 📂 Project Structure

```
Number-Guess/
│── main.py
└── Readme.md
```

## ▶️ How to Run

1. Clone the repository:

```bash
git clone https://github.com/your-username/Number-Guess.git
```

2. Open the project folder:

```bash
cd Number-Guess
```

3. Run the program:

```bash
python main.py
```

## 🎮 How to Play

1. Enter the maximum value for the guessing range.
2. The computer randomly selects a number between **0** and the entered value.
3. Enter your guesses.
4. The game will provide hints:
   - **Guess is greater** → Your guess is too high.
   - **Guess is smaller** → Your guess is too low.
5. Keep guessing until you find the correct number.
6. The program displays the total number of attempts taken.

## 💻 Example

```
Enter an integral value from 0 till which you wanna guess: 50

Enter your guess: 20
Guess is smaller

Enter your guess: 35
Guess is greater

Enter your guess: 28
Correct guess

Total number of guesses you took are: 3
```

## 🚀 Future Improvements

- Add difficulty levels (Easy, Medium, Hard)
- Limit the number of attempts
- Add a replay option
- Maintain a high-score leaderboard
- Build a graphical interface using Tkinter or Pygame

## 👨‍💻 Author

**Harsh Ahuja**

---

⭐ If you found this project useful, consider giving it a star on GitHub!