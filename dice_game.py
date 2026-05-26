'''
Sierra Andreason IS 303-A04
- Objective: A simple dice game where the player rolls against the computer
- Design Functions: Roll dice (random library), 
determine winner, play round, show scoreboard

Inputs: 
- player input(string)
- random dice-library import (range: 1-6)

Processes: 
-def roll_die(): uses random to roll a dice with an integer range of 1-6
-def determine_winner(): defines player vs computer roll, compares the two, determines results
-def show_scores(scores): uses scores parameter from main() to print round score
-def show_summary(scores): shows all scores in summary format, called upon at end of main()
-def ask_number_of_rounds(): asks user's input for number of rounds, uses while/try/except to handle errors
-def play_round(): calls upon roll_die() function, calls upon determine_winner function, using both functions, it tallies up each's score
-def main(): defines score, holds tally count as dictionary starting at 0, asks for player input to continue, shows score summary if not

Outputs: 
-each round's results
-summary 


'''
import random


def roll_die():
    return random.randint(1, 6)


def determine_winner(player_roll, computer_roll):
    if player_roll > computer_roll:
        return "player"
    elif computer_roll > player_roll:
        return "computer"
    else:
        return "tie"


def show_scores(scores):                       
    print(f"Score — You: {scores['player']} | Computer: {scores['computer']}")


def show_summary(scores):        
    print("\n--- Final Summary ---")
    print(f"You won {scores['player']} time(s).")
    print(f"The computer won {scores['computer']} time(s).")

    if scores["player"] > scores["computer"]:
        print("Overall winner: YOU!")
    elif scores["computer"] > scores["player"]:
        print("Overall winner: Computer.")
    else:
        print("Overall: It's a tie!")


def ask_number_of_rounds():
    while True:
        try:
            rounds = int(input("How many rounds? "))
            if rounds < 1:
                print("Please enter at least 1.")
            else:
                return rounds
        except ValueError:
            print("That's not a number. Try again.")


def play_round(scores):
    player = roll_die()
    computer = roll_die()
    print(f"You rolled {player}. The computer rolled {computer}.")

    winner = determine_winner(player, computer)

    if winner == "player":
        scores["player"] += 1
        print("You won this round!")
    elif winner == "computer":
        scores["computer"] += 1
        print("The computer won this round!")
    else:
        print("It's a tie!")


def main():
    scores = {"player": 0, "computer": 0}      

    while True:
        play_round(scores)                      
        show_scores(scores)                     

        again = input("Play again? (yes/no): ")
        if again.lower() != "yes":
            break

    show_summary(scores)                        


main()