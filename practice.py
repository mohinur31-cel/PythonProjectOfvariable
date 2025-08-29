import random

target = random.randint(1, 10)
guess = 0

while guess != target:
    guess = int(input("1-10 এর মধ্যে একটি সংখ্যা guess করো: "))
    if guess < target:
        print("Too low!")
    elif guess > target:
        print("Too high!")

print("Congratulations! You guessed it!")