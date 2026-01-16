import random

word_list = ["frajer","učenec","flákač"]

slovo = random.choice(word_list)

print(slovo)

uhodnuti = input("Hádej písmeno: ").lower()

for pismeno in slovo:
    if pismeno == uhodnuti:
        print("Správně")
    else:
        print("Špatně")