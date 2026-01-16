cislo1 = float(input("Zadejte první číslo: "))
cislo2 = float(input("Zadejte druhé číslo: "))
operace = input("Zadejte operci: (+. -, /, *)")
if operace == "+":
    print(f"Výsledek: {cislo1 + cislo2}")
elif operace == "-":
    print(f"Výsledek: {cislo1 - cislo2}")
elif operace == "/":
    print(f"Výsledek: {cislo1 / cislo2}")
    elif cislo2 =0:
        print("Nelze dělit nulou")
elif operace == "*":
    print(f"Výsledek. {cislo1 * cislo2}")
if cislo2 =0:
        print("Nelze dělit nulou")
else:
    print("Zadali jste špatnou operaci.")
    