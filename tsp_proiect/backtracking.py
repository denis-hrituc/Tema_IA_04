import time


def rezolva_tsp_backtracking(n, matrice, mod="toate", timp_max=None, y_max=None):
    t0 = time.perf_counter()

    if n <= 0:
        return [], 0, 0, 0.0
    if n == 1:
        return [0, 0], 0, 1, 0.0

    vizitat = [False] * n
    traseu_curent = [0] * n
    traseu_curent[0] = 0
    vizitat[0] = True

    best_traseu = None
    best_cost = float("inf")
    numar_solutii = 0
    oprit_din_timp = False

    def bt(k, cost_curent):
        nonlocal best_traseu, best_cost, numar_solutii, oprit_din_timp

        if mod == "timp" and timp_max is not None:
            if time.perf_counter() - t0 >= timp_max:
                oprit_din_timp = True
                return True

        if cost_curent >= best_cost:
            return False

        if k == n:
            cost_total = cost_curent + matrice[traseu_curent[n - 1]][traseu_curent[0]]
            numar_solutii += 1

            if cost_total < best_cost:
                best_cost = cost_total
                best_traseu = traseu_curent[:] + [traseu_curent[0]]

            if mod == "prima":
                return True

            if mod == "y_solutii" and y_max is not None and numar_solutii >= y_max:
                return True

            return False

        ultimul = traseu_curent[k - 1]
        for oras in range(1, n):
            if not vizitat[oras]:
                vizitat[oras] = True
                traseu_curent[k] = oras

                stop = bt(k + 1, cost_curent + matrice[ultimul][oras])

                vizitat[oras] = False

                if stop:
                    return True

        return False

    bt(1, 0)

    durata = time.perf_counter() - t0
    if best_traseu is None:
        best_traseu = []
        best_cost = float("inf")

    return best_traseu, best_cost, numar_solutii, durata