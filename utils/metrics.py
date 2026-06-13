import numpy as np
import networkx as nx

def calculate_jains_index(values):
    """[FAIRNESS]: Mengukur stabilitas distribusi beban grid."""
    n = len(values)
    return (sum(values)**2) / (n * sum(np.array(values)**2)) if n > 0 else 0

def zz_expectation_fast(state, i, j):
    """[ACCURACY]: Vektorisasi CPU untuk korelasi ZZ."""
    results = np.asarray(state, dtype=np.int8)
    za = 1 - 2 * results[:, i]
    zb = 1 - 2 * results[:, j]
    return float(np.mean(za * zb))

def calculate_cvar_energy_fast(results, subG, index, alpha=0.15):
    """[NOVELTY]: Fokus pada 15% rute evakuasi terbaik."""
    results_np = np.asarray(results, dtype=np.int8)
    shots = results_np.shape[0]
    total_cuts = np.zeros(shots, dtype=np.float32)
    
    max_w = max([subG[u][v].get('weight', 1.0) for u, v in subG.edges()])
    for u, v in subG.edges():
        i, j = index[u], index[v]
        w = subG[u][v].get('weight', 1.0) / max_w
        zi, zj = 1 - 2 * results_np[:, i], 1 - 2 * results_np[:, j]
        total_cuts += 0.5 * w * (1.0 - zi * zj)
        
    total_cuts = np.sort(total_cuts)[::-1]
    k = max(1, int(alpha * shots))
    return float(np.mean(total_cuts[:k]))