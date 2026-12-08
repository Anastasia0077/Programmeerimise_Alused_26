import random   # Vajalik juhuslike arvude genereerimiseks (ülesanne 12)

# ÜLESANNE 7   Sõna või lause analüüs

print("Ülesanne 7: Sõna või lause analüüs")
tekst = input("Sisesta sõna või lause: ").lower()  # Loeme teksti ja teeme väiketähtedeks
täishaalikud = "aeiouõäöü"
kaashaalikud = "bcdfghjklmnpqrsšzžtvwxy"
kirjavahemärgid = ".,!?;:-()\"'"

täish_arv = 0
kaash_arv = 0
tühikute_arv = 0
kirjavahem_arv = 0

# Käime teksti täht-tähelt läbi ja loendame sobivad märgid
for mark in tekst:
    if mark in täishaalikud:
        täish_arv += 1
    elif mark in kaashaalikud:
        kaash_arv += 1
    elif mark == " ":
        tühikute_arv += 1
    elif mark in kirjavahemärgid:
        kirjavahem_arv += 1

print(f"Täishäälikuid: {täish_arv}")
print(f"Kaashäälikuid: {kaash_arv}")

# Kuvame tühikud ja kirjavahemärgid, kui tekstis oli tühikuid (ehk sisestati lause)
if tühikute_arv > 0 or kirjavahem_arv < 0:
    print(f"Tühikuid: {tühikute_arv}")
    print(f"Kirjavahemärke: {kirjavahem_arv}")
print()

# ÜLESANNE 8   Nimed

print("Ülesanne 8: Nimed")

nimed = []

# Küsime kasutajalt 5 nime ja lisame need loendisse
for i in range(5):
    nimi=input(f"Sisesta {i + 1}. nimi: ")
    nimed.append(nimi)

# Salvestame viimasena lisatud nime enne sorteerimist
viimane_nimi=nimi[-1]

# Kuvame nimed tähestiku järjekorras (algset loendit muutmata)
print("Nimed tähestiku järjekorras:", sorted(nimed))
print("Viimasena lisatud nimi oli:", viimane_nimi)

# Võimalus nimekirjas olevaid nimesid muuta
soov=input("Kas soovid mõnde nime muuta? (jah/ei): ").lower()
if soov == "jah":
    print("Praegune nimekiri:", nimed)
    vana_nimi = input("Millist nime soovid muuta?: ")
    if vana_nimi in nimed:
        indeks = nimed.index(vana_nimi)  # Leiame muudetava nime asukoha
        uus_nimi = input("Sisesta uus nimi: ")
        nimed[indeks] = uus_nimi  # Asendame nime
        print("Uuendatud ja sorteeritud nimekiri:", sorted(nimed))
    else:
        print("Sellist nime loendis ei ole.")
print()

# ÜLESANNE 12   Min ja max vahetamine

print("Ülesanne 12: Min ja max vahetamine")

arvud = []

# Genereerime 10 juhuslikku täisarvu vahemikus 1 kuni 100
for _ in range(10):
    arvud.append(random.randint(1, 100))

print("Algne loend:", arvud)

# Leiame väikseima ja suurima väärtuse ning nende asukohad (indeksid)
min_arv = min(arvud)
max_arv = max(arvud)
min_indeks = arvud.index(min_arv)
max_indeks = arvud.index(max_arv)

print(f"Väikseim arv: {min_arv}, suurim arm: {max_arv}")

# Vahetame elemendid omavahel
arvud[min_indeks], arvud[max_indeks] = arvud[max_indeks], arvud[min_indeks]

print("Loend pärast vahetust:", arvud)
print()