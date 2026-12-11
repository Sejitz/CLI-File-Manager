import os 
#===============
print("==== HHQ Files (Manager) ====")
print("-------------------------------------------------------------------------")
print("Currrnt DIR: ", os.getcwd())
print("-------------------------------------------------------------------------")
#===============


current_list = os.listdir(os.getcwd())

for x in current_list:
    print(x)
# print(current_list)