import random


def citeste_matrice(cale):
    with open(cale, "r", encoding="utf-8") as f:
        n = int(f.readline().strip())
        matrice = []
        for _ in range(n):
            linie = f.readline().strip()
            matrice.append(list(map(int, linie.split())))
    return n, matrice


def genereaza_matrice_aleatorie(n, seed=None):
    if seed is not None:
        random.seed(seed)

    matrice = [[0 for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            c = random.randint(1, 100)
            matrice[i][j] = c
            matrice[j][i] = c
    return matrice