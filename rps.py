import random 
import time

print("welcome to rock paper scissors!")
time.sleep(0.5)
print("how to play:")
time.sleep(0.5)
print("rock < scissors < paper < rock.")
combinations = ("rock", "paper", "scissors")

def compturn():
    return random.choice(combinations)
computereasy = compturn()

global outcome
outcome = "x"

while outcome != "l2":

    if outcome == "won":
        print("i picked..." + computereasy)
        print("you picked... " + choice)
        print("do you want to play again?")
        again1 = input("").lower
        if (again1 == "y") or ("yes"): # i think this should be not equal to instead of equal to.  issue is that after play again condition is ran if i input a answer that isnt yes no or y n it still goes to level two on won condtion
            outcome = "l2"
            print("level2")
            
        elif (again1 == "n") or ("no"):
            print("okay bye!")
            exit()
        else:
            print("invalid response")
            again1 = input("").lower

    elif outcome == "draw" or outcome == "lost":
        print("i picked..." + computereasy)
        print("you picked... " + choice)
        print("would you like to play again?")
        again1 = input("").lower
        if (again1 == "y") or ("yes"):
            print("okay!")
            outcome = "x"
        elif (again1 == "n") or ("no"):
            print("okay bye!")
            exit()
        else:
            print("invalid response")
            again1 = input("").lower

    elif outcome == "x":
        choice = input("Press r (rock), p (paper), s (scissors): ").lower()
        while choice not in ("r", "p", "s"):
            print("invalid selection")
            choice = input("Press r (rock), p (paper), s (scissors): ").lower()     
        
        computereasy = compturn()  
        
        if choice == "r" and computereasy == "rock":
            print("its a draw!")
            choice = "rock"
            outcome = "draw"

        elif choice == "r" and computereasy == "paper":
            print("you won!")
            choice = "rock"

            outcome = "won"
        elif choice == "r" and computereasy == "scissors":
            print("you lost!")
            choice = "rock"
            outcome = "lost"

        elif choice == "s" and computereasy == "rock":
            print("you lost!")
            choice = "scissors"
            outcome = "lost"

        elif choice == "s" and computereasy == "paper":
            print("you won!")
            choice = "scissors"
            outcome = "won"

        elif choice == "s" and computereasy == "scissors":
            print("its a draw!")
            choice = "scissors"
            outcome = "draw"

        elif choice == "p" and computereasy == "rock":
            print("you won")
            choice = "paper"
            outcome = "won"

        elif choice == "p" and computereasy == "paper":
            print("its a draw")
            choice = "paper"
            outcome = "draw"

        elif choice == "p" and computereasy == "scissors":
            print("you lost!")
            choice = "paper"
            outcome = "lost"    
        






    
          