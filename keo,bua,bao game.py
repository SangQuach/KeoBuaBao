from random import randint # mở thư viện để random
computer=randint(0,2)      # sử dụng thư viện để random
if computer == 0:
    computer="bua"
if computer == 1:
    computer="keo"
if computer == 2:
    computer="bao"
    tra_loi = ["keo", "bua", "bao"]
while True:
    print("enter keo, bua, bao")
    player=input("you choose:")
    
    print("computer choose:", computer)
    print("________")

    if player == computer:
        print("draw")
    else:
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


       
