import random
import string

password = {}

try :
    with open ("password.txt","r") as file:
        for line in file:
            website,pwd = line.strip().split(":")
            password[website]=pwd
except:
    pass

def generate_passwoed():
    chars = string.ascii_letters+string.digits+"!@#$%&"
    password ="".join(random.choice(chars) for _ in range(8))
    return password
while True:
    print("\n---------PERSONAL PASSWORD MANAGER=---------")
    print("1. SAVE PASSWORD")
    print("2. VIEW PASSWORD")
    print("3. GENERATE PASSWORD")
    print("4. EXIT")

    choice = input("Enter your choice :")

    if choice =="1":
        site = input("enter website ")
        pwd=input("Enetr password")

        password[site]= pwd

        with open("password.txt","a") as file:
            file.write(F"{site}:{pwd}\n")
        print("SAVE !")

    elif choice=="2":
        if not password:
            print("nop data")
        else:
            for site , pwd in password.items():
                print(site,":",pwd)
    elif choice == "3":
        print(" Generated password",generate_passwoed())

    elif choice=="4":
        print("ok bye..")
        break
    else:
        print("In-valid input")


