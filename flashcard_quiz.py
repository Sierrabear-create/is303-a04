'''
Sierra Andreason IS 303-A04
- Objective: Quizzes the user on flashcards with 
randomized order and score tracking
- Design Functions: Create card deck, shuffle (random library), 
ask question, track score, show results

Inputs: 
-player's input (string stored as a dictionary in a list. Q+A format. )
-player's input for guessing the correct answer. (Needs to be word for word or it's wrong?) --While/try/except __Error: 

constants: 
-import random 

Processes: 

helpers: 
-def create_deck(): (adds cards using user input, while/try/except loop, add more cards while loop?)
-def shuffle_deck(): (random)
-def number_of_rounds(): (user input)

those who call upon the helpers: 
-def 
-def

Call to Main
-def main(): (calls to start the show, holds most important info all can reference from)
-scores tally lives here

Outputs: 
-questions to user
-shows summary of results

Decomposition: 
-random ordered flashcards
-keeps track of score (accumulator-two lists, one right one wrong? count starts at 0, defined in main():)
-inputs user's info as a card (so, dictionary within a list?)
-shows results

'''
import random 

#helpers
def create_deck():
    flashcard_dict = {}

    while True:
      question = input("Add question here: ").strip()
      answer = input("Add answer here: ").strip()

      if not question or not answer:
         print("Please enter both a question and answer input, please. ")
         continue 
    
      flashcard_dict[question] = answer
      add_more = input("Add another flashcard? (yes/no)").lower()
      if add_more == "no":
         break
    return flashcard_dict

def shuffle_deck(flashcard_dict):
    keys = list(flashcard_dict.keys())   
    random.shuffle(keys)                 
    return keys                          
#I learned that you can shuffle items in a dictionary by shuffling its keys. 

def ask_question(question, correct_answer):
    tries = 3

    while tries > 0:
        user_answer = input(f"{question} ").strip().lower()

        if user_answer == correct_answer.lower():
            print("Correct!")
            return True               

        tries -= 1                    

        if tries > 0:
            print(f"Wrong! You have {tries} try/tries left.")
        else:
            print(f"Out of tries! The answer was: {correct_answer}")

    return False                     
    
def show_results(score, total):
    print("\n--- Results ---")
    print(f"You got {score} out of {total} correct.")

    percentage = score / total * 100  

    if percentage == 100:
        print("Perfect score! Amazing!")
    elif percentage >= 70:
        print("Good work! Keep it up!")
    else:
        print("Keep practicing — you'll get there!")


#define main
def main():
    flashcard_dict = create_deck()                    
    total = len(flashcard_dict)
    score = 0

    again = input("Would you like to be quizzed? (yes/no): ").lower()
    if again != "yes":
        print("Maybe next time!")
        return                                            


    print("----------------------------------")
    print("Welcome! Let's get started below.")
    print("----------------------------------")

    shuffled_keys = shuffle_deck(flashcard_dict)  
    correct_answer = None        
    for question in shuffled_keys:                        
        result = ask_question(question, correct_answer)
        if result:
            score += 1

    show_results(score, total) 




main()