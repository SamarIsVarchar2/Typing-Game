import typer

print("Type the words and hit enter within the time limit!")

# chose the level of difficulty game
# print("choose the level "+
# "1. Easy (10 sec)\n"+
# "2. Medium (5 sec) \n"+
# "3. Hard (3 sec) \n")
# level = int(input("Enter Your choice: "))

 # level up game
level = 1 
total_score = 0
# Play three rounds of a speed typing game. round 1 than 2 than 3
while level < 4:
    score = 0
    print('level ' + str(level))
    for round in range(1, 4):
        print("Round " + str(round))

        words_to_type = typer.pick_random_words(typer.level_name(level))
        #print(str(typer.level_time_to_answer(typer.level_name(level))))
        #print(words_to_type)
        passed = typer.play_round(words_to_type,typer.level_time_to_answer(typer.level_name(level)))
        score = 10
        total_score += score
        if not passed: # if not true (false)
            print("Oops!.")
            total_score = total_score - score
            level = 4   # to break the while loop and end the game
            break
            
    level +=1

print("Thanks for playing! Your score is " + str(total_score) +".")
     
            
