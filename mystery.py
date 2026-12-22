import os
os.makedirs("mystery_box",exist_ok=True)
os.chdir("mystery_box")
with open("main.py","w")as file:
    pass
with open("api.py","w")as file:
    pass
with open("game.py","w")as file:
    pass
os.chdir("..")
os.makedirs("results",exist_ok=True)
os.chdir("results")
with open("history.txt","w")as file:
    pass