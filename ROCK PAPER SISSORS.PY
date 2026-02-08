import random

choices = ['rock', 'paper', 'scissors']
user_score, comp_score = 0, 0

while True:
    user = input("Choose (rock/paper/scissors) or 'quit': ").lower()
    if user == 'quit': break
    comp = random.choice(choices)
    print(f"You: {user}, Computer: {comp}")
    if user == comp: print("Tie!")
    elif (user == 'rock' and comp == 'scissors') or (user == 'paper' and comp == 'rock') or (user == 'scissors' and comp == 'paper'):
        user_score += 1
        print("You win!")
    else:
        comp_score += 1
        print("Computer wins!")
    print(f"Score - You: {user_score}, Computer: {comp_score}")