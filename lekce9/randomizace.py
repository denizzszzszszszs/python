import random 


cislo = random.randint(1,10)
print(cislo)


kostka = random.randint(1,6)
print(f"Hod kostky: {kostka}")

ovoce = ["Jablko", "Pomeranč", "Banán"]
ovoce[1] = "Broskev"
ovoce.append("Jahoda")
print(ovoce[-1])
print(ovoce[0])
print(ovoce[1])
print(random.choice(ovoce))

zaplati = ["Jakub", "René", "Augustýn"]
print(zaplati[0])
print(zaplati[1])
print(zaplati[2])
print(f"Za účet zaplatí: {random.choice(zaplati)}")

ovoce = ["Jablka", "Pomeranče", "Banány"]
zelenina = ["Rajčata", "Brokolice"]
vnoreny_seznam = [ovoce, zelenina]
print(vnoreny_seznam[1][0])
print(vnoreny_seznam[0][2])