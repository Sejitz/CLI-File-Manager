import os

current_dir = os.chdir('/storage/emulated/0/')

def list_dir():  
    current_list = os.listdir(os.getcwd())   
    for x in current_list:
        print(x)

