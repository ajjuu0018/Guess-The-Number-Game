import random
target = random.randint(1, 100)
while True:
    guess = int(input("guess the number between 1 and 100: "))
    if guess < target:
        print("too low")
    elif guess > target:
        print("too high")
    else:
        print("congratulations! you guessed the number.")
        break