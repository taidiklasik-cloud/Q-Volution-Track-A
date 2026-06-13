from qiskit import QuantumCircuit
import numpy as np

class QiskitEngine:
    def build_circuit(self, subG, gamma, beta, scale_factor=1):
        nodes = list(subG.nodes())
        node_to_idx = {node: i for i, node in enumerate(nodes)}
        n_qubits = len(nodes)
        qc = QuantumCircuit(n_qubits)

        # [NOVELTY]: RX Warm-start (Disalin dari Rigetti)
        for i in range(n_qubits): qc.rx(np.pi / 2, i)

        max_w = max([subG[u][v].get('weight', 1.0) for u, v in subG.edges()])
        for u, v in subG.edges():
            idx_u, idx_v = node_to_idx[u], node_to_idx[v]
            angle = 2.0 * gamma * (subG[u][v].get('weight', 1.0) / max_w)
            
            # ZNE Folding (Disalin dari Rigetti)
            for _ in range(scale_factor): qc.cx(idx_u, idx_v)
            qc.rz(angle, idx_v)
            for _ in range(scale_factor): qc.cx(idx_u, idx_v)

        for i in range(n_qubits): qc.rx(2.0 * beta, i)
        return qc, node_to_idx