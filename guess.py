import random

secret_number = random.randint(1, 10)
while True:
  print("=====game start====")
  print("0. type '0' to stop")
  guess = int(input("Enter your guess numbers[1-10]:"))
  if guess == 0:
    print("Game Over")
    break
  elif guess == secret_number:
    print("You win")
  else:
    print("Try again")



