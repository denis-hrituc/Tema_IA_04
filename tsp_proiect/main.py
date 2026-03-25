import argparse
import time

from io_utils import citeste_matrice
from backtracking import rezolva_tsp_backtracking
from nearest_neighbor import rezolva_tsp_nn, rezolva_tsp_nn_multistart, rezolva_tsp_nn_timp
from nn_aima import rezolva_tsp_nn_aima, rezolva_tsp_nn_aima_multistart
from performance import ruleaza_experiment


def afiseaza_rezultat(n, traseu, cost, nr_solutii, durata, algoritm, mod):
    print(f"N = {n}")
    print(f"Algoritm = {algoritm}")
    print(f"Mod = {mod}")
    print(f"Traseu optim găsit = {traseu}")
    print(f"Cost minim = {cost}")
    print(f"Numărul de soluții găsite = {nr_solutii}")
    print(f"Timp de execuție = {durata:.6f} sec")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("fisier", nargs="?", help="Fișierul cu matricea TSP")
    parser.add_argument("--mod", choices=["prima", "toate", "timp", "y_solutii"], default="prima")
    parser.add_argument("--timp", type=float, default=60.0)
    parser.add_argument("--y", type=int, default=10)
    parser.add_argument("--algoritm", choices=["bt", "nn", "nn_aima"], default="bt")
    parser.add_argument("--experiment", action="store_true", help="Rulează experimentul de performanță")
    args = parser.parse_args()

    if args.experiment:
        ruleaza_experiment()
        return

    if not args.fisier:
        parser.error("Trebuie oferit un fișier cu matricea TSP sau --experiment")

    n, matrice = citeste_matrice(args.fisier)
    t0 = time.perf_counter()

    if args.algoritm == "bt":
        traseu, cost, nr_solutii, durata = rezolva_tsp_backtracking(
            n, matrice, mod=args.mod, timp_max=args.timp, y_max=args.y
        )
        afiseaza_rezultat(n, traseu, cost, nr_solutii, durata, "bt", args.mod)

    elif args.algoritm == "nn":
        if args.mod == "prima":
            traseu, cost = rezolva_tsp_nn(n, matrice, start=0)
            durata = time.perf_counter() - t0
            afiseaza_rezultat(n, traseu, cost, 1, durata, "nn", args.mod)

        elif args.mod == "y_solutii":
            traseu, cost, nr_solutii = rezolva_tsp_nn_multistart(n, matrice)
            durata = time.perf_counter() - t0
            afiseaza_rezultat(n, traseu, cost, nr_solutii, durata, "nn", args.mod)

        elif args.mod == "timp":
            traseu, cost, nr_solutii, durata = rezolva_tsp_nn_timp(n, matrice, args.timp)
            afiseaza_rezultat(n, traseu, cost, nr_solutii, durata, "nn", args.mod)

        else:
            traseu, cost = rezolva_tsp_nn(n, matrice, start=0)
            durata = time.perf_counter() - t0
            afiseaza_rezultat(n, traseu, cost, 1, durata, "nn", args.mod)

    else:  # nn_aima
        if args.mod == "prima":
            traseu, cost = rezolva_tsp_nn_aima(n, matrice, start=0)
            durata = time.perf_counter() - t0
            afiseaza_rezultat(n, traseu, cost, 1, durata, "nn_aima", args.mod)

        elif args.mod == "y_solutii":
            traseu, cost, nr_solutii = rezolva_tsp_nn_aima_multistart(n, matrice)
            durata = time.perf_counter() - t0
            afiseaza_rezultat(n, traseu, cost, nr_solutii, durata, "nn_aima", args.mod)

        else:
            traseu, cost = rezolva_tsp_nn_aima(n, matrice, start=0)
            durata = time.perf_counter() - t0
            afiseaza_rezultat(n, traseu, cost, 1, durata, "nn_aima", args.mod)


if __name__ == "__main__":
    main()