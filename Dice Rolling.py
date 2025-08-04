import random
DICE_ART = {
    1: (
        "+-----+",
        "|     |",
        "|  *  |",
        "|     |",
        "+-----+"
    ),
    2: (
        "+-----+",
        "| *   |",
        "|     |",
        "|   * |",
        "+-----+"
    ),
    3: (
        "+-----+",
        "| *   |",
        "|  *  |",
        "|   * |",
        "+-----+"
    ),
    4: (
        "+-----+",
        "| * * |",
        "|     |",
        "| * * |",
        "+-----+"
    ),
    5: (
        "+-----+",
        "| * * |",
        "|  *  |",
        "| * * |",
        "+-----+"
    ),
    6: (
        "+-----+",
        "| * * |",
        "| * * |",
        "| * * |",
        "+-----+"
    )
}

def roll_dice():
    return random.randint(1, 6)

def print_dice(number):
    for line in DICE_ART[number]:
        print(line)

def main():
    print("Simple ASCII Dice Simulator")
    while True:
        user_input = input("Press Enter to roll the dice (or type 'q' to quit): ").strip().lower()
        if user_input == 'q':
            print("Thanks for playing")
            break
        roll = roll_dice()
        print(f"\nYou rolled a {roll}!")
        print_dice(roll)
        print()

if __name__ == "__main__":
    main()
