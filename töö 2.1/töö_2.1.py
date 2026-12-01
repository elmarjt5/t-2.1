
#a) Programm küsib eesnime. Kui nimi on Juku, kuvatakse „Lähme Jukuga kinno!“, muidu teatatakse, et täna kinno ei minda.

#Programm peab Juku ära tundma ka siis, kui nimi on kirjutatud suurtähtedega (JUKU) või väiketähtedega (juku).
#Kui nimi on kirjutatud ainult suurtähtedega, lisa märkus „Ära karju, Juku!“.


eesnimi = input("Sisesta oma eesnimi: ")

if eesnimi.lower() == "juku":
    print("Lähme Jukuga kinno!")
    
    if eesnimi.isupper():
        print("Ära karju, Juku!")

    # b) Vanuse kontroll ja pileti valimine
    vanus = input("Sisesta oma vanus: ")

    if not vanus.isdigit():
        print("Sisesta palun täisarvuline vanus.")
    else:
        vanus = int(vanus)

        if vanus < 0 or vanus > 100:
            print("Viga. Vanus peab olema vahemikus 0-100.")
        elif vanus < 6:
            print("Alla 6-aastased lapsed ei pea pileti eest maksma.")
        elif 6 <= vanus <= 14:
            print("Osta lastepilet.")
        elif 15 <= vanus <= 65:
            print("Osta täispilet.")
        else:
            print("Osta sooduspilet.")
else:
    print("Täna kinno ei minda.")








# Ülesanne 1. Allahindlus

try:
    alghind = float(input("Sisesta toote alghind: ").replace(",", "."))

    if alghind < 0:
        print("Hind ei saa olla negatiivne!")
    else:
        if alghind > 700:
            hind = alghind * 0.7
        else:
            hind = alghind

        print("Lõplik hind:", round(hind, 2), "€")

except ValueError:
    print("Sisesta arv!")



# Ülesanne 2. Müük

try:
    hind = float(input("Sisesta toote hind: ").replace(",", "."))

    if hind < 0:
        print("Hind ei saa olla negatiivne!")
    elif hind <= 10:
        hind = hind * 0.9
        print("Lõplik hind:", round(hind, 2), "€")
    else:
        hind = hind * 0.8
        print("Lõplik hind:", round(hind, 2), "€")

except ValueError:
    print("Sisesta arv!")






# Ülesanne 3. Arvu märk

try:
    arv = int(input("Sisesta täisarv: "))

    if arv > 0:
        if arv % 2 == 0:
            print("Arv on positiivne ja paaris.")
        else:
            print("Arv on positiivne ja paaritu.")
    elif arv < 0:
        print("Arv on negatiivne.")
    else:
        print("Arv on null.")

except ValueError:
    print("Sisesta täisarv!")





# Ülesanne 4. Temperatuur

try:
    temperatuur = float(input("Sisesta toatemperatuur: ").replace(",", "."))

    if temperatuur > 18:
        print("Toas on soe.")
    else:
        print("Toas on jahe.")

except ValueError:
    print("Sisesta arv!")



    # Ülesanne 14. Ruut

try:
    a = float(input("Sisesta esimese külje pikkus: ").replace(",", "."))
    b = float(input("Sisesta teise külje pikkus: ").replace(",", "."))
    c = float(input("Sisesta kolmanda külje pikkus: ").replace(",", "."))
    d = float(input("Sisesta neljanda külje pikkus: ").replace(",", "."))

    if a <= 0 or b <= 0 or c <= 0 or d <= 0:
        print("Pikkus peab olema positiivne!")
    elif a == b and b == c and c == d:
        print("Võib olla ruut.")
    else:
        print("Ei saa olla ruut.")

except ValueError:
    print("Sisesta arv!")
