import random

def rolling_dice():
    dice1 = random.randint(1, 6)
    dice2 = random.randint(1, 6)
    print(f"Sum of the dice is {dice1} + {dice2} = {dice1 + dice2}")
    return dice1 + dice2

def play_game():
    print("Welcome to the game CRAPS")
    start = input("For starting the game press s: ")

    if start == "s":
        point = None

        while True:
            sum_of_dices = rolling_dice()

            if point is None:
                if sum_of_dices in [7, 11]:
                    print("You won!! Congratulations!!")
                    break
                elif sum_of_dices in [2, 3, 12]:
                    print("You lost :(")
                    break
                else:
                    point = sum_of_dices
                    print(f"Your point is now {point}")
            else:
                if sum_of_dices == point:
                    print("You won!! Congratulations!!")
                    break
                elif sum_of_dices == 7:
                    print("You lost :(")
                    break
    else:
        print("You pressed wrong button")

play_game()
