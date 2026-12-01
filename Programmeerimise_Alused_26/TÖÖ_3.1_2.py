while True:
    print("\nTee valik: ")
    print("1. Sisestatakse 15 arvu. Määrata, mitu neist on täisarvud. for kasutades")
    print("2. Küsi kasutajalt arv A ja leia kõigi naturaalarvude summa vahemikus 1 kuni A. for kasutades")
    print("3. Sisestatakse 8 arvu. Leida nende korrutis (ainult positiivsete arvude puhul).")
    print("4. Koosta programm, mis väljastab ekraanile arvude ruudud vahemikus 10 kuni 20. 10^2, 11^2, 12^2, ..., 20^2")
    print("5. Koosta programm, mis arvutab ainult negatiivsete arvude summa N sisestatud arvu seast.")
    print("6. Klaviatuurilt sisestatakse N arvu. Koosta programm, mis määrab sisestatud arvude seast negatiivsete arvude arvu, positiivsete arvude arvu ja nullide arvu.")
    print("7. Väljastada ekraanile arvud, mis on K-ga jaguvad vahemikust [A, B].")
    print("8. Koosta programm, mis prindib tollide ja sentimeetrite teisendustabeli (1 toll = 2,5 cm) väärtuste jaoks 1 kuni 20 tolli.")
    print("9. Panka pandi S eurot 3% intressiga. Määrata, kui suureks summa muutub N aasta järel.")
    print("10. Klaviatuurilt sisestatakse 10 arvu paari. Võrdle igas paaris olevaid arve ja väljasta neist suurem arv.")
    print("11. Leia kahekohaliste paaritute arvude korrutis, mis on jaguvad juhuslikult genereeritud arvuga.")
    print("12. välju")

    valik = input("Vali tegevus: ")

    if valik == "12":
        break

    elif valik == "1":
        # 1. Sisestatakse 15 arvu.
        # Määrata, mitu neist on täisarvud.
        # while kasutades

        i = 0
        while i < 15:
            try:
                arv = float(input(f"{i+1}. arv: "))
                if arv.is_integer():
                    print(f"{arv} on täisarv.")
                else:
                    print(f"{arv} ei ole täisarv.")
            except ValueError:
                print("Palun sisestage arv.")
            i += 1

    elif valik == "2":
        # 2. Küsi kasutajalt arv A ja leia kõigi naturaalarvude summa vahemikus 1 kuni A.
        # for kasutades

        try:
            A = int(input("Sisesta arv A: "))
            summa = 0

            for i in range(1, A + 1):
                summa += i

            print(f"Summa vahemikus 1 kuni {A} on {summa}.")

        except ValueError:
            print("Palun sisestage täisarv.")

    elif valik == "3":
        # 3. Sisestatakse 8 arvu.
        # Leida nende korrutis (ainult positiivsete arvude puhul).

        korrutis = 1

        for i in range(8):
            try:
                arv = float(input(f"{i+1}. arv: "))

                if arv > 0:
                    korrutis *= arv

            except ValueError:
                print("Palun sisestage arv.")

        print(f"Positiivsete arvude korrutis on {korrutis}.")

    elif valik == "4":
        # 4. Arvude ruudud vahemikus 10 kuni 20.

        for i in range(10, 21):
            print(f"{i}^2 = {i**2}")

    elif valik == "5":
        # 5. Negatiivsete arvude summa N sisestatud arvu seast.

        try:
            N = int(input("Sisesta arvude kogus N: "))
            summa = 0

            for i in range(N):
                arv = float(input(f"{i+1}. arv: "))

                if arv < 0:
                    summa += arv

            print(f"Negatiivsete arvude summa on {summa}.")

        except ValueError:
            print("Palun sisestage arv.")

    elif valik == "6":
        # 6. Negatiivsete arvude, positiivsete arvude ja nullide arv.

        try:
            N = int(input("Sisesta arvude kogus N: "))

            negatiivsed = 0
            positiivsed = 0
            nullid = 0

            for i in range(N):
                arv = float(input(f"{i+1}. arv: "))

                if arv < 0:
                    negatiivsed += 1
                elif arv > 0:
                    positiivsed += 1
                else:
                    nullid += 1

            print(f"Negatiivsete arvude arv: {negatiivsed}")
            print(f"Positiivsete arvude arv: {positiivsed}")
            print(f"Nullide arv: {nullid}")

        except ValueError:
            print("Palun sisestage arv.")

    elif valik == "7":
        # 7. Arvud, mis jaguvad K-ga vahemikust [A, B].

        a = int(input("Sisesta A: "))
        b = int(input("Sisesta B: "))
        k = int(input("Sisesta K: "))

        if k != 0:
            for i in range(a, b + 1):
                if i % k == 0:
                    print(i)
        else:
            print("K ei saa olla 0.")

    elif valik == "8":
        # 8. Tollide ja sentimeetrite teisendustabel.

        for toll in range(1, 21):
            cm = toll * 2.5
            print(f"{toll} tolli = {cm} cm")

    elif valik == "9":
        # 9. Panka pandi S eurot 3% intressiga.
        # Määrata, kui suureks summa muutub N aasta järel.

        S = float(input("Sisesta summa S: "))
        N = int(input("Sisesta aastate arv N: "))

        summa = S * (1.03 ** N)

        print(f"Summa {N} aasta pärast on {summa:.2f} eurot.")

    elif valik == "10":
        # 10. Sisestatakse 10 arvu paari.
        # Leida igas paaris suurem arv.

        for i in range(10):
            arv1 = float(input("Sisesta esimene arv: "))
            arv2 = float(input("Sisesta teine arv: "))

            if arv1 > arv2:
                print(f"Suurem arv on {arv1}")
            elif arv2 > arv1:
                print(f"Suurem arv on {arv2}")
            else:
                print("Arvud on võrdsed.")

    elif valik == "11":
        # 11. Kahekohaliste paaritute arvude korrutis,
        # mis jaguvad juhuslikult genereeritud arvuga.

        juhuarv = random.randint(1, 9)
        korrutis = 1
        kogus = 0

        print(f"Juhuslik arv on {juhuarv}")

        for i in range(11, 100, 2):
            if i % juhuarv == 0:
                korrutis *= i
                kogus += 1

        if kogus > 0:
            print(f"Arvude korrutis on {korrutis}.")
        else:
            print("Sobivaid arve ei leitud.")

    else:
        print("Vale valik!")
