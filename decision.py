import utils
def decision(p,c):
    if p==c:
        print("Its a draw!!!")
    elif(p=="stone"and c=="scissor")or(p=="scissor"and c=="paper")or (p=="paper" and c=="stone"):
        print(" Hurray You win !!!")
        utils.player_score+=1
    else:
        print("Computer win!")
        utils.computer_score+=1
