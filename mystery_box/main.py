import os
from game import generate_mystery
from api import get_fact
def save_results(challange,reward,mood,fact):
    with open("results/history.txt","a")as file:
        file.write("MYSTERY BOX")
        file.write(f"challange:{challange}\n")
        file.write(f"reward:{reward}\n")
        file.write(f"mood:{mood}\n")
        file.write(f"fact:{fact}\n")
        file.write("--------------------------------------------------\n")
def show_menu():
    print("""===========================
                 PYTHON MYSTERY BOX
             ===========================
    ==========================================
           1.OPEN A MYSTERY BOX
           2.VIEW PREVIOUS HISTORY
           3.EXIT
    ========================================== """)
    ask=input("ENTER YOUR CHOICE:")
    return ask
#main program
while True:
    ask=show_menu()
    if ask=="1":
        print("MYSTERY BOX OPEN")
        challange,reward,mood=generate_mystery()
        fact=get_fact()
        print("========================================")
        save_results(challange,reward,mood,fact)
    elif ask=="2":
        print("DISPLAY HISTORY.....")
        with open("results/history.txt","r")as file:
                history=file.read()
                if history:
                    print(history)
                else:
                    print("no history found")
    elif ask=="3":
        print("GOOD BYE YOU CHOOSE EXIST")
        break
    else:
        print("INVALID CHOICE")
        print("PLEASE ENTER AGAIN")