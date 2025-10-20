import random
print("=== code along 2: guessing game ===")

secret = random.randint(1, 5000)
attempt = 0
guess = None
while guess != secret:
    guess = int(input("Guess a number between 1 and 5000: "))
    attempt += 1

    if attempt > 5:
        print ("Sorry you failed to guess the number in 3 or less attempts")
        break

        guess = int(input("Guess a number between 1 and 5000: "))
    if guess < secret:
        print("Your guess is too low.Try again.")
        continue
    if guess > secret:
        print("Your guess is too high.Try again")
        continue
    print(f" You got it in {attempt} attempts")
    break

print("game over")


