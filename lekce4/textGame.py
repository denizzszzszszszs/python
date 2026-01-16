print("Vítejte v mé textové agentuře: ")
jmeno = input("Zadejte jméno: ")
print(f"Hráč: {jmeno}, vítej ve hře.")
print("Nacházíš se ve škole, kam se vydáš?")
print("1) Jídelna")
print("2) Třída")
print("3) Sál")
volba = input("Zadejte jednu z možností: ")
if volba == "1":
    print("Našel jsi kuchařku")
    print("Co uděláš?")
    print("1) Dáš si oběd")
    print("2) Nelíbí se ti výběr, takže si nic nedáš")
    volba = input("Zadejte jednu z možností: ")
    if volba == "1":
        print("Už nemáš hlad. Vyhrál jsi!")
    elif volba == "2":
        print("Vyhladověl jsi. Prohrál jsi")
elif volba == "2":
    print("Našel jsi učitelku")
    print("Co uděláš?")
    print("1) Pozdravíš jí")
    print("2) Utečeš")
    volba = input("Zadejte jednu z možností: ")
    if volba == "1":
        print("Taky tě pozdraví a dá ti jedničku. Vyhrál jsi!")
    elif volba == "2":
        print("Naštve se, prohrál jsi.")
elif volba == "3":
    print("Našel jsi klavír a můžeš cvičit. Vyhrál jsi!")

input("Pro ukončení hry, stiskněte ENTER!")