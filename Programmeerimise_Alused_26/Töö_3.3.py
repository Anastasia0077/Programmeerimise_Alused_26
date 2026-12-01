print("*** Arvu numbrid ***")  # Valed jutumärgid
print()
while True:
    try:
        arv = abs(int(input("Sisesta täisarv => ")))  # Üks sulg oli puudu
        break
    except ValueError:  # Koolon oli puudu
        print("See ei ole täisarv")
if arv == 0:  # Võrdluseks vajame ==
    print("Nulliga pole mõtet midagi teha")
else:
    kogus = 0
    summa = 0  # Muudetud == väärtuseks =
    b = arv
    while b > 0:
        number = b % 10
        summa += number  # Vale liitmine
        kogus += 1
        b = b // 10  # Viidud "while" tsükli sisse, sest vastasel juhul tsükkel ei lõpe kunagi.
    print("Arvus on", kogus, "numbrit")  # Koma oli puudu
    print("Numbrite summa:", summa)

# Õige programmi tulemus
# *** Arvu numbrid ***

# Sisesta täisarv => tere
# See ei ole täisarv
# Sisesta täisarv => 4.5
# See ei ole täisarv
# Sisesta täisarv => 2026
# Arvus on 4 numbrit
# Numbrite summa: 10
