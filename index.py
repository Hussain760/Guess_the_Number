from random import choice

print("\t\t🎯 GUESS THE NUMBER 🎯")

levels = ["Easy", "Medium", "Hard", "Expert"]

def game(bot_number, counter):
    while(True):
        try:
            userGuess = int(input("🤔 Enter Your Guess OR Press 🚪 0 to Quit: "))
            if userGuess < 0:
                raise ValueError
            counter += 1
            break
        except ValueError:
            print("\n\t❌ Please Enter a Positive Number.\n")

    if userGuess == 0:
        return None

    if userGuess == bot_number:
        print(f"\n\t🎉 {userGuess} is Correct! 💥 You Defeated Me! 🏆")
        print(f"\n\t📊 It took you {counter} guesses.\n")
    elif userGuess < bot_number:
        print(f"\n\t📉👇 {userGuess} is Smaller than My Number.\n")
        game(bot_number, counter)
    else:
        print(f"\n\t📈☝️ {userGuess} is Greater than My Number.\n")
        game(bot_number, counter)

def matchDifficulty(num):
    botNumber = choice(range(num)) + 1
    print(f"\n\t🎲 I have chosen a Number between 1 and {num}. 🍀 Good Luck!\n")

    game(botNumber, 0)

    replay = input("🔄 Press any key to Play Again OR Press 🛑 0 to Quit: ")
    if replay == "0":
        exit()
    else:
        return None

while(True):
    for i, level in enumerate(levels):
        print(f"🎮 {i + 1}: {level}")

    while(True):
        try:
            difficulty = int(input("⚙️ Choose the Difficulty (1-4) OR Press 🚪 0 to Quit: "))
            if difficulty < 0:
                raise ValueError
            break
        except ValueError:
            print("\n\t❌ Please Enter a Positive Number.\n")

    if difficulty == 0: exit()

    match difficulty:
        case 1:
            matchDifficulty(50)
            continue
        case 2:
            matchDifficulty(100)
            continue
        case 3:
            matchDifficulty(1000)
            continue
        case 4:
            matchDifficulty(10000)
            continue
        case _:
            print("\n\t⚠️ Please Choose One of the Difficulty Levels.\n")
            continue