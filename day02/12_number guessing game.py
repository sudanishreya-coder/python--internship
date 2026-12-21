import random

number = random.randint(1, 20)

for i in range(5):
    guess = int(input("Guess the number: "))

    if guess == number:
        print("Correct! You Win")
        break
    elif guess > number:
        print("Too High")
    else:
        print("Too Low")

else:
    print("Game Over")
    print("The number was", number)