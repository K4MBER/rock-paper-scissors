import random
import time 

answer = random.randint(1, 5)
print("Guess my number between 1 and 5")
guess = int(input())

tries = 1
while guess != answer:
    if guess < answer:
        print("Too low, try again:")
        tries += 1
    else:
        print("Too high, try again:")
        tries += 1
        
    
    guess = int(input())

print("You got it! it took this many attempts:" + str(tries))
print("The number was:", answer)
time.sleep(1)

print("do you want to play level 2")
level2 = input("")

while level2 != "yes":
    if level2 == "no":
        print("okay see you!")
    else:
        print("answer is not valid please respond with yes or no")

    level2 = input("")

print("welcome to level 2")

answer2 = random.randint(1,10)
lives = 5
print("you have 5 lives.")
print("guess the number between 1 - 10 you have 5 lives")
guess2 = int(input())

while lives != 0 and guess2 != answer2:
    if guess2 < answer2:
        lives -= 1
        print("too low, try again lives remaining:" + str(lives))
    else:
        lives -= 1
        print("too high, try again lives remaining:" + str(lives))
    guess2 = int(input())

if lives == 0:
    print("you lost!")
else:
    print("you won!")