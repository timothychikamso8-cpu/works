vault = {}

def add(vault):
    name = input("input your name here: ")
    secret = input("input your secret here:  " )
    vault[name] = secret

def view(vault):
    name= input("input your name here: ")
    if name in vault:
        print(vault[name])
    else:
        print(" name not found")    

def quit(vault);
    break

while True:
    1 = add(vault)
    2 = view(vault)
    3 = quit(vault)

    task = int(input("input your request here: "))

    if task == 1:
       print('1')

    elif task == 2: 
       print("2")

    elif task  == 3
        print("3")


    else
    

