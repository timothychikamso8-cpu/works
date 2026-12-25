import random

code = random.randint(100,999)


def check_code(code):
    retry = 0
    while retry < 3:
            passcode = int(input("put in the passcode :"))
            if passcode == code:
                 print("access granted")
                 break
            else:
               print("access denied")
               if passcode < code:
                    print("hint : higher")
               else:
                    print("hint : lower")
                   
    except ValueError:
            print("pls input a nunmber")
            retry += 1


    if retry == 3:
        print(" LOCKED OUT")

check_code(code)
