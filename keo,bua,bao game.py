print("enter keo, bua, bao")
player=input("you choose:")   
from random import randint
computer=randint(0,2)
if computer == 0:
    computer="bua"
if computer == 1:
    computer="keo"
if computer == 2:
    computer="bao"

print("computer choose:", computer)
print("________")

if player == computer: 
    print("draw") 
else:   #ngc lại
    if player == "keo":
        if computer == "bua":
            print("you lose")
        else:
            print("you win")    

    elif player == "bua":
        if computer == "bao":
            print("you lose")
        else:
            print("you win")              

    elif player == "bao":
        if computer == "keo":
            print("you lose")
        else:
            print("you win")                   

    else:
        print("nhap sai!, vui long nhap lai")