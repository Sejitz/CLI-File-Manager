import os

current_dir = os.chdir('/storage/emulated/0/hhq_files')

def list_dir():  
    current_list = os.listdir(os.getcwd())   
    for index,x in enumerate(current_list):
        print(index,"|",x)
        print("\033[5m" + "─" * 65 + "\033[0m")

def functions():
    while True:
        func = input("> ").upper()
        
        