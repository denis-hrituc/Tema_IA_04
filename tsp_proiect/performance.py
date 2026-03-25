import random
import time
import matplotlib.pyplot as plt

from io_utils import genereaza_matrice_aleatorie
from backtracking import rezolva_tsp_backtracking
from nearest_neighbor import rezolva_tsp_nn, rezolva_tsp_nn_multistart


def _măsoară(fn, *args, **kwargs):
    t0 = time.perf_counter()
    rezultat = fn(*args, **kwargs)
    durata = time.perf_counter() - t0
    return rezultat, durata


def ruleaza_experiment():
    
    valori_n_bt = [5, 8, 10, 12]
    valori_n_nn = [5, 8, 10, 12, 15, 20, 30, 50]

    random.seed(42)

    instante_bt = {n: genereaza_matrice_aleatorie(n) for n in valori_n_bt}
    instante_nn = {n: genereaza_matrice_aleatorie(n) for n in valori_n_nn}

    bt_prima = []
    bt_y = []
    nn_prima = []
    nn_y = []

    for n in valori_n_bt:
        matrice = instante_bt[n]

        _, t1 = _măsoară(rezolva_tsp_backtracking, n, matrice, mod="prima")
        _, t2 = _măsoară(rezolva_tsp_backtracking, n, matrice, mod="y_solutii", y_max=n)
        _, t3 = _măsoară(rezolva_tsp_nn, n, matrice, start=0)
        _, t4 = _măsoară(rezolva_tsp_nn_multistart, n, matrice)

        bt_prima.append(t1)
        bt_y.append(t2)
        nn_prima.append(t3)
        nn_y.append(t4)

        print(f"N={n} | BT prima={t1:.6f}s | BT y={t2:.6f}s | NN prima={t3:.6f}s | NN multi={t4:.6f}s")

    fig, axes = plt.subplots(1, 2, figsize=(14, 5), constrained_layout=True)

    axes[0].plot(valori_n_bt, bt_prima, marker="o", label="BT - prima")
    axes[0].plot(valori_n_bt, bt_y, marker="o", label="BT - y_solutii")
    axes[0].plot(valori_n_bt, nn_prima, marker="o", label="NN - start=0")
    axes[0].plot(valori_n_bt, nn_y, marker="o", label="NN - multistart")
    axes[0].set_title("Timp de rulare - scară liniară")
    axes[0].set_xlabel("N")
    axes[0].set_ylabel("Timp (secunde)")
    axes[0].grid(True, alpha=0.3)
    axes[0].legend()

    axes[1].plot(valori_n_bt, bt_prima, marker="o", label="BT - prima")
    axes[1].plot(valori_n_bt, bt_y, marker="o", label="BT - y_solutii")
    axes[1].plot(valori_n_bt, nn_prima, marker="o", label="NN - start=0")
    axes[1].plot(valori_n_bt, nn_y, marker="o", label="NN - multistart")
    axes[1].set_title("Timp de rulare - scară logaritmică")
    axes[1].set_xlabel("N")
    axes[1].set_ylabel("Timp (secunde)")
    axes[1].set_yscale("log")
    axes[1].grid(True, which="both", alpha=0.3)
    axes[1].legend()

    fig.suptitle("Comparație Backtracking vs Nearest Neighbor", fontsize=14)
    fig.savefig("comparare_performanta.png", dpi=160)
    plt.close(fig)

    print("Grafic salvat: comparare_performanta.png")

    nn_prima_extins = []
    nn_y_extins = []
    for n in valori_n_nn:
        matrice = instante_nn[n]
        _, t1 = _măsoară(rezolva_tsp_nn, n, matrice, start=0)
        _, t2 = _măsoară(rezolva_tsp_nn_multistart, n, matrice)
        nn_prima_extins.append(t1)
        nn_y_extins.append(t2)

    fig, ax = plt.subplots(figsize=(8, 5), constrained_layout=True)
    ax.plot(valori_n_nn, nn_prima_extins, marker="o", label="NN - start=0")
    ax.plot(valori_n_nn, nn_y_extins, marker="o", label="NN - multistart")
    ax.set_title("Scalare NN pentru N mai mari")
    ax.set_xlabel("N")
    ax.set_ylabel("Timp (secunde)")
    ax.grid(True, alpha=0.3)
    ax.legend()
    fig.savefig("nn_scalare.png", dpi=160)
    plt.close(fig)

    print("Grafic salvat: nn_scalare.png")


if __name__ == "__main__":
    ruleaza_experiment()