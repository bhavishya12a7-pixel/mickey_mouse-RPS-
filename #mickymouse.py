import sys
import random
from enum import Enum

game_count = 0
class RPS(Enum):
    ROCK = 1
    PAPER = 2
    SCISSORS = 3

playagain = True

while playagain:
    # Everything inside the game MUST be indented under the while loop
    playerchoice = input("\nEnter..... \n1 for Rock, \n2 for Paper, and \n3 for Scissors \n\n")
 
    # 1. Check if it's NOT a number, OR if the number is out of bounds
    if not playerchoice.isdigit() or int(playerchoice) < 1 or int(playerchoice) > 3:
        print("Please choose between 1, 2, and 3.")
        sys.exit("Closing game due to invalid input.") # Stops the game safely

    # 2. It is now 100% safe to convert to an integer
    player = int(playerchoice)

    computerchoice = random.choice("123")
    computer = int(computerchoice)

    print(" ")
    # Using your RPS Enum to print out the neat word version instead of just numbers
    print(f"Your choice: {str(RPS(player)).replace('RPS.', '')}.")
    print(f"Python choice: {str(RPS(computer)).replace('RPS.', '')}.")
    print(" ")

    def decide_result(player, computer):
        if player == 1 and computer == 3:
            return "You win!"
        elif player == 2 and computer == 1:
             return "You win!"
        elif player == 3 and computer == 2:
             return "You win!"
        elif player == computer:
             return "Tie game !!"
        else:
             return "Python wins!"


    game_result = decide_result(player, computer)
    print(game_result)


    game_count += 1

    print(f"\n Game count : {str(game_count)}")

    # Asking if they want to play again
    user_input = input("\nDo you want to play again? \nEnter Y to play again, or any other key to quit:").strip().lower()

    if user_input == "y":
        print("Welcome back!")
        # playagain stays True, loop repeats
    else:
        print("Thanks for playing!")
        print("Byeee")
        playagain = False # Breaks the loop and exits cleanly
