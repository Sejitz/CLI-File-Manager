import os
from CORE.systems import list_dir, functions

def interface():
    print("Syntax: 'O1' to Open 1st file/folder\n        'D1' to Delete 1st file/folder\n")
    print("\033[1m \033[96m" + "═" * 27 + "HHQ Files (Manager)" + "═" * 26 + "\033[0m ")
    print("\033[96m" + "═" * 73 + "\033[0m")
    print(f"Currrnt DIR: \033[92m{os.getcwd()}\033[0m")
    print("\033[96m" + "═" * 73 + "\033[0m")

    list_dir()

    print("\033[96m" + "═" * 73 + "\033[0m")

    print("[O]PEN  [B]ACK  [R]FRESH  [D]ELETE  [Q]UIT")
    
    functions()
    
def run():
    interface()