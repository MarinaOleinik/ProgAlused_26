# 1. Ostunimekiri
# Loo list ['piim', 'leib', 'või']. Lisa lõppu juust, algusesse munad, eemalda või. Sorteeri tähestiku järgi ja väljasta iga toode eraldi real numbriga.
tooted=['piim', 'leib', 'või']
print("Tooted enne muutmist:", tooted)
tooted.append('juust')
print("Tooted pärast juustu lisamist:", tooted)
tooted.insert(0, 'munad')
print("Tooted pärast munade lisamist:", tooted)
tooted.remove('või') 
print("Tooted pärast või eemaldamist:", tooted)
tooted.sort()
print("Tooted pärast sorteerimist:", tooted)
for i, toode in enumerate(tooted, 1):  #1 tähendab, et loendamine algab 1-st
    print(f"{i}. {toode}")
print("Tooted kokku: ",len(tooted))
# 1. Ostunimekiri
# Küsi iga toote kohta eraldi, kas kasutaja soovib seda osta: 
# piim, sai, leib ja vähemalt kaks toodet veel. 
# Hinnad loo juhuslikult: round(random.uniform(0.5, 3), 2). 
# Kui kasutaja ostab, küsi kogus ja kontrolli isdigit()-ga. 
# Lõpus kuva tšekk: toode, kogus, hind, summa ja kõige all kogusumma.
# listide kasutades
from random import *
hinnad=[]  # tühi list hindade jaoks 
for toode in tooted:
    hind = round(uniform(0.5, 3), 2)
    hinnad.append(hind)
print("Tooted ja hinnad:")
for i in range(len(tooted)):
    print(f"{tooted[i]}: {hinnad[i]} €")
arve=[] # tühi list arve jaoks
kokku=0
for ost in tooted:
    while True:
        vastus = input(f"Kas soovid osta {ost}? (jah/ei): ").strip().lower()
        if vastus in ['jah', 'ei']:
            break
        else:
            print("Palun sisesta 'jah' või 'ei'.")
    if vastus == 'jah':
        while True:
            kogus = input(f"Kui palju {ost} soovid osta? ")
            if kogus.isdigit() and int(kogus) > 0:
                kogus = int(kogus)
                break
            else:
                print("Palun sisesta positiivne täisarv.")
        summa = kogus * hinnad[tooted.index(ost)]
        kokku += summa
        print(f"Ostetud: {kogus} x {ost} = {summa:.2f} €")
        arve.append((ost, kogus, hinnad[tooted.index(ost)], summa))
if kokku==0:
    print("Sa ei ostnud midagi.")
else:
    print(f"\nArve nr {randint(1000, 9999)}:")
    for ost, kogus, hind, summa in arve:
        print(f"{ost}: {kogus} x {hind:.2f} € = {summa:.2f} €")   
    print(f"Kokku: {kokku:.2f} €")
# 2. Hinded
# Antud on hinnete list. Väljasta hinnete arv, keskmine (kaks komakohta), 
# parim ja halvim hinne ning mitu viit on.
hinded=[]
for i in range(randint(1,5),randint(5,50)): # hinnete arv on juhuslik arv 1-50
    hinne=randint(1,5) # hinne on juhuslik arv 1-5
    hinded.append(hinne)
print("Hinded:", hinded)
print("Hindete arv:", len(hinded))
keskmine = round(sum(hinded)/len(hinded),2)
print("Keskmine hinne:", keskmine)
print("Parim hinne:", max(hinded))
print("Halvim hinne:", min(hinded))
print("Viiteid on:", hinded.count(5))   # viiteid on: