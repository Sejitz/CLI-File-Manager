import os
from CORE.systems import list_dir

def interface():
    print("\033[1m \033[96m" + "═" * 27 + "HHQ Files (Manager)" + "═" * 26 + "\033[0m ")
    print("\033[96m" + "═" * 73 + "\033[0m")
    print(f"Currrnt DIR: \033[92m{os.getcwd()}\033[0m")
    print("\033[96m" + "═" * 73 + "\033[0m")

    list_dir()

    print("\033[96m" + "═" * 73 + "\033[0m")
    
def run():
    interface()