i = 5
while i <= 5:
    print(i)
    i += 1 
# opakování ahoj 10x

pocet = 1
while pocet <= 10:
    print(f"AHOJ")
    pocet += 1

# 10-1 - START
odpocet = 10
while odpocet >= 1:
    print(f"Odpočet: {odpocet}")
    odpocet -= 1
print("START")

# heslo
heslo = input("Zadejte heslo: ")
while heslo != "Dvorak":
    print("Špatné heslo sry")
    heslo = input("Zadejte heslo: ")
print("Gratuluji")

# menu aplikace
print("AHIJKA")
print("=========MENU=========")
print("1) Start hry")
print("2) Obchod")
print("3) Exit")
while True: 
    volba = input("Zadejte možnost: ")
    if volba == "1":
        while True:
            print("Level 1")
            volba = input("1) Exit")
            if volba == "1":
                exit()
    elif volba == "2":
        print("ve vývoji")
    elif volba == "3":
        exit()