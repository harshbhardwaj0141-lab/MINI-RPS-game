from show_score import show_score
from cmp_choice import cmp_choice
from decision import decision
from utils import options

def game():
    while True:
        print("---------------Game-----------------")
        print("1. Start the Game ")
        print("2. Show score ")
        print("3. Exit ")
        choice=input("Enter 1, 2, 3 ")
        if choice.isdigit():
            choice=int(choice)
            if choice==1:
                player=input("enter stone/paper/scissor ").lower().strip()
                if player in options:
                    cmp=cmp_choice()
                    print("computer chooses",cmp)
                    decision(player,cmp)
                else:
                    print("Enter right option")
            elif choice==2:
                show_score()
            elif choice==3:
                print("Thankyou")
                break
            

        else:
            print("invalid choice")
game()