import random
import os

with open ("file.txt","w") as f:
    f.write("")

    file_name = ""

def get_file():
    global file_name
    while True:
        file_name = input("input file name here: ")
        if os.path.isfile(file_name):
           print(file_name)
           break 
        print("file not found")

def show_file(file_name):
    with open(file_name, ) as f:
        lines =f.readlines()
        count = len(lines)
    result = os.path.getsize(file_name)
    print(f"size:{result},lines :{count}")

def shred_file(file_name):
    def shred_file(file_name):
    result = os.path.getsize(file_name)
    chars = "abcdefghijklmnopqrstuvwxyz0123456789"
    junk = ""
    for i in range(result):
        junk += random.choice("abc")
    with open(file_name, "") as f:
        f.write(junk)


def confirm_file():def shred_file(file_name):
    while True:
        choice = input("input confirmation here(y/n): ").strip().lower()
        if choice in ("yes","y"):
            return True

        elif choice in ("no","n"):
            return False

        else:
            print("polease input yes or no")
            
            
            
def delete_file(file_name):
    os.remove(file_name)
    print (f"{file_name} was deleted succesfully")

get_file()
show_file(file_name)
if confirm_file():
    delete_file(file_name)
else:
    print("file cancelled")
