from nearest_neighbor import rezolva_tsp_nn


def _incarca_aima():
    try:
        from aima3.search import UndirectedGraph
        return UndirectedGraph
    except Exception:
        return None


def _construieste_graf(n, matrice):
    UndirectedGraph = _incarca_aima()
    if UndirectedGraph is None:
        return None

    graf_dict = {}
    for i in range(n):
        graf_dict[i] = {}
        for j in range(n):
            if i != j:
                graf_dict[i][j] = matrice[i][j]
    return UndirectedGraph(graf_dict)


def rezolva_tsp_nn_aima(n, matrice, start=0):
    
    _ = _construieste_graf(n, matrice)
    return rezolva_tsp_nn(n, matrice, start=start)


def rezolva_tsp_nn_aima_multistart(n, matrice):
    best_traseu = None
    best_cost = float("inf")

    for start in range(n):
        traseu, cost = rezolva_tsp_nn_aima(n, matrice, start=start)
        if cost < best_cost:
            best_cost = cost
            best_traseu = traseu

    return best_traseu, best_cost, n