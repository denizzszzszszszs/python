cislo1 = float(input("Zadejte první číslo: "))
cislo2 = float(input("Zadejte druhé číslo: "))
operace = input("Zadejte operci: (+. -, /, *)")
if operace == "+":
    print(f"Výsledek: {cislo1 + cislo2}")
elif operace == "-":
    print(f"Výsledek: {cislo1 - cislo2}")
elif operace == "/":
    print(f"Výsledek: {cislo1 / cislo2}")
elif operace == "*":
    print(f"Výsledek. {cislo1 * cislo2}")
else:
    print("Zadali jste špatnou operaci!")
    