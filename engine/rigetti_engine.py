from pyquil import get_qc, Program
from pyquil.gates import RX, RZ, CNOT, MEASURE
import numpy as np

class RigettiEngine:
    def build_circuit(self, subG, gamma, beta, scale_factor=1):
        nodes = list(subG.nodes())
        index = {node: i for i, node in enumerate(nodes)}
        m = len(nodes)
        prog = Program()

        # [NOVELTY]: RX Warm-start
        for q in range(m): prog += RX(np.pi / 2, q)

        max_w = max([subG[u][v].get('weight', 1.0) for u, v in subG.edges()])
        for u, v in subG.edges():
            i, j = index[u], index[v]
            angle = 2.0 * float(gamma) * (subG[u][v].get('weight', 1.0) / max_w)
            # ZNE Folding
            for _ in range(scale_factor): prog += CNOT(i, j)
            prog += RZ(angle, j)
            for _ in range(scale_factor): prog += CNOT(i, j)

        for q in range(m): prog += RX(2.0 * float(beta), q)
        return prog, index