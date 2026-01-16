while True:
    ucet = float(input("Zadejte celkovou částku účtu: "))
    procenta = float(input("Zadejte výši spropitného v %: "))
    osoby = float(input("Zadejte počet osob, co platí: "))
    spropitne = ucet * (procenta / 100)
    cena = ucet + spropitne
    podil = cena / osoby
    print(f"Každý zaplatí: {podil:.2f}")
    print(f"(Dohromady: {cena:.2f})")
    while True:
        volba = input("Chcete pokračovat?: ")
        if volba == "ano":
            break
        elif volba == "ne":
            exit()
        else: 
            print("Zadejte správnou odpověď")