import random

rock = "Kámen"
paper = "Papír"
scissors = "Nůžky"

vyhra = 0
prohry = 0
celkem = 0
while True:
    game_images = [rock, paper, scissors, exit]
    vyber_hrace = int(input("Co si vybereš? Napiš 0 pro kámen, 1 pro papír nebo 2 pro nůžky, 3 pro ukončení hry: "))
    vyber_computer = random.randint(0, 2)
    if vyber_hrace < 0 or vyber_hrace > 3:
        print("Zadal(a) jsi neplatné číslo. Prohráváš.")
    else:
        print("Tvoje volba: ")
        print(game_images[vyber_hrace])
        print("Volba počítače: ")
        print(game_images[vyber_computer])

        if vyber_hrace == 3:
            print("Konec")
            exit()

        if vyber_hrace == vyber_computer:
            print("Remíza")
            celkem +=1
        elif vyber_hrace == 0 and vyber_computer == 2:
            print("Kámen drtí nůžky. Vyhrál jsi")
            celkem +=1
            vyhra +=1
        elif vyber_hrace == 1 and vyber_computer == 0:
            print("Papír balí kámen. Vyhrál jsi")
            celkem +=1
            vyhra +=1
        elif vyber_hrace == 1 and vyber_computer == 0:
            print("Papír balí kámen. Vyhrál jsi")
            celkem +=1
            vyhra +=1
        else:
            print("Prohrál jsi.")
            celkem +=1
            prohry +=1
    print(f"Výhry: {vyhra}, prohry: {prohry}, celkem her: {celkem}.")
