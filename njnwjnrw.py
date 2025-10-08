import random

ile_losowalo = 0
ile_szesc = 0
while True:
    r = random.randint(1,6)
    print(r)
    if ile_szesc == 10 and r == 6:
        ile_losowalo += 1
        break
    if r == 6:
        ile_szesc += 1 
    if r != 6:
        ile_szesc = 0
    ile_losowalo += 1
print(ile_losowalo)


