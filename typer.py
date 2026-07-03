import word_bank
import random 
import time 

def level_name(level):
    if level == 1:
        return "easy"
    elif level == 2:
        return "medium"
    elif level == 3:
        return "hard"

def level_time_to_answer(level):
    if level == "easy":
        return 10
    elif level == "medium":
        return 5
    elif level == "hard":
        return 3

def get_random_word(mode):
    """Returns a random word with a word length based on the given mode."""
    if mode == "hard":
        words = word_bank.hard_words
    elif mode == "medium":
        words = word_bank.medium_words
    else:
        words = word_bank.easy_words

    return random.choice(words)

def pick_random_words(mode):
    word = get_random_word(mode)
    return  word

def play_round(words, seconds):
    """Returns True if the user successfully completed the round."""
    # Run a stopwatch for the time it takes the user to respond.
    start = time.time()
    #print('start'+ str(start))
    print("Type the following word: " + words)
    response = input("(" + str(seconds) + " seconds) "+ "\n")
    stop = time.time()
    #print('stop'+ str(stop))

    # Fail the round if a word is mispelled or if time runs out.
    within_time_limit = stop - start < seconds
    return response == words and within_time_limit

 
