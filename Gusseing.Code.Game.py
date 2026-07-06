'Gusseing Code Game'


correct_answer= 5
guess_limit= 4
guess_count=1
while guess_count <= guess_limit :
    guess_count += 1
    your_guess= int(input("enter your guess:  "))
    if your_guess == correct_answer:
        print(" Congrats!! you won the game!")
        break
print(" sorry! you lost the game.")