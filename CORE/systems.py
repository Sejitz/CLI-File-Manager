import os

current_dir = os.chdir('/storage/emulated/0/hhq_files')

def list_dir():  
    current_list = os.listdir(os.getcwd())   
    for index,x in enumerate(current_list):
        print(index,"|",x)
        # print("\033[5m" + "─" * 65 + "\033[0m")
    return current_list

def functions():
    current_list = os.listdir(os.getcwd())   
    while True:
        func = str(input("> ").strip().upper())
        
        if not func:
            continue
            
        operation = func[0]
        target = func[1:] or None


        try:
            if target is not None:
                target = int(target)
                name = current_list[target]
            else:
                name = None
            if operation == 'O':
                if target is None:
                    print("Please select a Target")
                else:
                    print(f"open {name}")
                    #==CONTINUE FROME HERE==
            elif operation == 'B':
                print("Back")
            elif operation == 'R':
                print("Refresh")
            elif operation == 'D':
                print("Delete")
            elif operation == 'Q':
                break
            else:
                print("Invalid!")
        except (ValueError,IndexError):
            print("Invalid selection")