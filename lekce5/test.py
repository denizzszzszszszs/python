otazky = [
    ("Kolik má ČR obyvatel?", "10mil"),
    ("V jakém městě je GMHS?", "V Praze")
    ]
body = 0
for otazka, spravna in otazky:
    odpoved = input(f"{otazka} Zadej odpověď: ")
    if odpoved == spravna:
        print("Správně")
        body +=1
    else:
        print("Špatně")
input(f"Získal jsi: {body} bodů/y")