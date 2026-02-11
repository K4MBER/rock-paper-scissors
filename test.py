import random


combinations = ("rock", "paper", "scissors")
def compturn():
    return random.choice(combinations)

computer = compturn()
print(computer)