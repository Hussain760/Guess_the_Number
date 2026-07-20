# 🎯 Guess the Number

A simple command-line **Guess the Number** game written in **Python**. Challenge yourself by choosing one of four difficulty levels and see how many guesses it takes to find the secret number!

---

## ✨ Features

* 🎮 Four difficulty levels

  * Easy (1–50)
  * Medium (1–100)
  * Hard (1–1000)
  * Expert (1–10000)
* 🎲 Randomly generated secret number every game
* 📈 Hints after each guess

  * Too High
  * Too Low
* 📊 Tracks the number of guesses
* 🔄 Replay option after each game
* ❌ Input validation for invalid or negative numbers
* 🛑 Quit the game anytime by entering `0`

---

## 📂 Project Structure

```text
Guess-the-Number/
│── index.py
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites

* Python 3.10 or later (required for the `match` statement)

### Clone the Repository

```bash
git clone https://github.com/Hussain760/guess-the-number.git
cd Guess-the-Number
```

### Run the Game

```bash
python index.py
```

---

## 🎮 How to Play

1. Launch the game.
2. Choose a difficulty level:

   * **1** → Easy
   * **2** → Medium
   * **3** → Hard
   * **4** → Expert
3. Enter your guesses.
4. The game will tell you whether your guess is:

   * 📉 Too low
   * 📈 Too high
5. Keep guessing until you find the correct number.
6. Your total number of guesses will be displayed.
7. Play again or quit.

---

## 🖥️ Example

```text
🎯 GUESS THE NUMBER 🎯

🎮 1: Easy
🎮 2: Medium
🎮 3: Hard
🎮 4: Expert

⚙️ Choose the Difficulty (1-4): 2

🎲 I have chosen a Number between 1 and 100. 🍀 Good Luck!

🤔 Enter Your Guess: 50
📈 50 is Greater than My Number.

🤔 Enter Your Guess: 25
📉 25 is Smaller than My Number.

🤔 Enter Your Guess: 37

🎉 37 is Correct! 💥 You Defeated Me! 🏆
📊 It took you 3 guesses.
```

---

## 🛠️ Built With

* 🐍 Python
* 🎲 `random.choice`

---

## 💡 Future Improvements

* 🏅 High score tracking
* ⏱️ Timer mode
* ❤️ Limited lives
* 💾 Save game statistics
* 🎵 Sound effects
* 🎨 Colored console output
* 🖥️ Graphical User Interface (GUI)

---

## 🤝 Contributing

Contributions are welcome!

If you have ideas for improvements or find a bug, feel free to open an issue or submit a pull request.

---

⭐ If you enjoyed this project, consider giving it a star on GitHub!
