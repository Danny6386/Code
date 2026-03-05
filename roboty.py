tab = input().split()

x = 0
wartosci = 0
czy_c = 0

for i in range(len(tab)):
    if tab[i] == 'x':
        if tab[i-1] == 'c':
            czy_c.append(True)
        else:
            czy_c.append(False)
        pom += 1
    elif tab[i] == 'c':
        wartosci.append(x)
        x = 0

pom1 = 0
pom2 = 0

for i in range(len(x)):
    if x[i] > pom1:
        pom1 = x[i]
        pom2 = wartosci[i]


