import time


def rezolva_tsp_nn(n, matrice, start=0):
    if n <= 0:
        return [], 0
    if n == 1:
        return [0, 0], 0

    start = start % n
    vizitat = [False] * n
    vizitat[start] = True

    traseu = [start]
    cost = 0

    for _ in range(n - 1):
        ultimul = traseu[-1]
        urmator = None
        best_cost = float("inf")

        for j in range(n):
            if not vizitat[j] and matrice[ultimul][j] < best_cost:
                best_cost = matrice[ultimul][j]
                urmator = j

        traseu.append(urmator)
        vizitat[urmator] = True
        cost += matrice[ultimul][urmator]

    cost += matrice[traseu[-1]][start]
    traseu.append(start)
    return traseu, cost


def rezolva_tsp_nn_multistart(n, matrice):
    if n <= 0:
        return [], 0, 0

    best_traseu = None
    best_cost = float("inf")

    for start in range(n):
        traseu, cost = rezolva_tsp_nn(n, matrice, start=start)
        if cost < best_cost:
            best_cost = cost
            best_traseu = traseu

    return best_traseu, best_cost, n


def rezolva_tsp_nn_timp(n, matrice, timp_max):
    t0 = time.perf_counter()

    if n <= 0:
        return [], 0, 0, 0.0

    best_traseu = None
    best_cost = float("inf")
    incercari = 0
    start = 0

    while time.perf_counter() - t0 < timp_max:
        traseu, cost = rezolva_tsp_nn(n, matrice, start=start)
        incercari += 1
        if cost < best_cost:
            best_cost = cost
            best_traseu = traseu
        start = (start + 1) % n

    durata = time.perf_counter() - t0
    return best_traseu, best_cost, incercari, durata