import numpy as np
import pandas as pd


def amdahl_speedup(p: float, n: int) -> float:
    """Amdahl yasasına göre speedup hesaplar."""
    return 1 / ((1 - p) + p / n)


def compute_data(p_values, max_cores: int):
    """
    Verilen p değerleri ve maksimum çekirdek sayısına göre
    speedup (S(N)) ve efficiency (E(N)) tablolarını üretir.
    """
    cores = np.arange(1, max_cores + 1)
    speedup_data = {"cores": cores}

    for p in p_values:
        col_name = f"p={p}"
        speedup_data[col_name] = [amdahl_speedup(p, int(n)) for n in cores]

    df_speedup = pd.DataFrame(speedup_data).set_index("cores")

    eff_data = {}
    for p in p_values:
        s_col = f"p={p}"
        eff_col = f"E(N), p={p}"
        eff_data[eff_col] = df_speedup[s_col] / cores

    df_efficiency = pd.DataFrame(eff_data, index=df_speedup.index)
    return cores, df_speedup, df_efficiency
