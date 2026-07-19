from random import choice

print("\t\tGUESS THE NUMBER")

levels = ["Easy", "Medium", "Hard", "Expert"]

for i, level in enumerate(levels):
    print(f"{i + 1}: {level}")

while(True):
    try:
        difficulty = int(input("Chosse the Difficulty: "))
        if difficulty <= 0:
            raise ValueError
        break
    except ValueError:
        print("\nPlease Enter a Positive Number.\n")


def game(bot_number, counter):
    while(True):
        try:
            userGuess = int(input("Enter the your Guess: "))
            if userGuess <= 0:
                raise ValueError
            counter += 1
            break
        except ValueError:
            print("\nPlease Enter a Positive Number.\n")

    if (userGuess == bot_number):
        print(f"\n{userGuess} is Correct. You Defeat Me!")
        print(f"\nIt took you {counter} guesses.")
    elif (userGuess < bot_number):
        print(f"\n{userGuess} is Smaller than My Number.\n")
        game(bot_number, counter)
    else:
        print(f"\n{userGuess} is Greater than My Number.\n")
        game(bot_number, counter)


match difficulty:
    case 1:
        botNumber = choice(range(50)) + 1

        print(f"\nI have chosen a Number between 1 to {50}\n")

        game(botNumber, 0)
    case 2:
        botNumber = choice(range(100)) + 1

        print(f"\nI have chosen a Number between 1 to {100}\n")

        game(botNumber, 0)
    case 3:
        botNumber = choice(range(1000)) + 1

        print(f"\nI have chosen a Number between 1 to {1000}\n")

        game(botNumber, 0)
    case _:
        botNumber = choice(range(100000)) + 1

        print(f"\nI have chosen a Number between 1 to {100000}\n")

        game(botNumber, 0)



