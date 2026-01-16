vaha = float(input("Zadejte svou váhu v kg: "))
vyska = float(input("Zadejte svou výšku v m: "))
bmi = vaha / (vyska ** 2)
print(f"Díky, tvoje BMI je: {bmi:.1f}")

if bmi <= 18.5 :
    print("Máš podváhu")
elif 18.5 <= bmi <= 24.9:
    print("Máš ideální váhu")
elif 25 <= bmi <= 29.9:
    print("Máš nadváhu")
elif 30 <= bmi <= 34.9:
    print("Máš obezitu I.stupně")
elif 35 <= bmi <= 39.9:
    print("Máš obezitu II.stupně")
else:
    print("Máš obezitu III.stupně")
