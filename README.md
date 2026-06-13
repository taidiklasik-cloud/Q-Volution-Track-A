# Q-volution Hackathon 2026 - Track A Proposed Strategy

This repository documents an individual proposed strategy for Track A of the Q-volution Hackathon 2026. The Track A task is to maximize the Power Energy Section (MPES) of an energy grid by formulating the problem as a weighted Max-Cut instance and solving it with a hybrid quantum-classical workflow.

This proposed strategy was not used as the final team solution because the team selected a stronger approach. It is kept here as documentation of the author's contribution: an integrated pipeline that combines established QAOA-based techniques, quantum-informed graph preconditioning, Optuna-based parameter optimization, and parallel execution for MPES-weighted grid optimization.

This work does not claim quantum advantage.

## Final Team Project Context

The final team project was published as **Quantum Dash | QAOA Optimization Suite**:

https://q-volution-hackathon.vercel.app/

The author also contributed to the content wording and communication of the final project website. Although the proposed strategy in `novelQAOA proposed strategy.ipynb` was not adopted as the team's final technical solution, this repository documents the author's technical exploration and supporting contribution to the final project presentation.

The final hackathon project received an **Honorable Mention**.

## Problem Context

Track A is sponsored by Rigetti Computing and focuses on energy grid optimization. The provided datasets represent weighted graph instances:

- `dataset/problemA.dat`: 21 nodes and 28 weighted edges.
- `dataset/problemB.dat`: 180 nodes and 226 weighted edges.

Each graph is treated as a weighted Max-Cut problem. A cut assignment is evaluated on the original graph weights, so the final metric remains tied to the MPES objective rather than only to the transformed or preconditioned graph.

## Proposed Contribution

The main contribution is pipeline-level integration. Rather than introducing a new quantum algorithm from scratch, this work combines several existing techniques into one experimental workflow:

1. Light-cone subgraph decomposition
   - The full grid graph is decomposed into local subgraphs around each edge.
   - This reduces the number of qubits required per QAOA circuit and makes the workflow more compatible with NISQ-style constraints.

2. QAOA-based quantum preconditioning
   - Local QAOA circuits estimate empirical ZZ correlations for representative subgraphs.
   - These correlations are used to construct a preconditioned graph.
   - A classical solver is then run on the preconditioned graph, while the resulting assignment is evaluated on the original MPES graph.

3. Optuna optimization
   - Optuna is used to tune QAOA parameters such as `gamma` and `beta`.
   - SQLite-backed Optuna studies are included for resumable experimentation.
   - The current repository includes an Optuna study with 30 completed trials in `MPES_Rigetti_Master_CVAR_Final.db`.

4. Parallel computing
   - Parallel execution is used for repeated subgraph and ZNE-style circuit evaluations.
   - The notebooks use CPU-aware worker allocation through `os.cpu_count()` and `concurrent.futures`.
   - This is an engineering contribution intended to reduce wall-clock time for repeated subgraph evaluations.

5. Evaluation metrics
   - Weighted cut value on the original graph.
   - Approximation-ratio style comparison against a classical baseline or proxy baseline.
   - CVaR-style objective for focusing optimization on high-quality samples.
   - Jain's fairness index as an auxiliary diagnostic for distribution stability.

## Repository Status

The current repository contains both exploratory notebooks and early modular code.

### Implemented or Present

- `novelQAOA proposed strategy.ipynb`
  - Main notebook containing the proposed strategy.
  - Includes standard QAOA comparison, CVaR objective, Optuna optimization, parallel execution, ZNE-style circuit folding, and fairness analysis.
  - The notebook records the proposed pipeline, but it should not be presented as the final team solution.
  - The final dashboard cells are still exploratory; one later analysis cell references variables that are not generated in the current sequential run.

- `test.ipynb`
  - Contains earlier PyQuil/QAOA experiments and quick validation snippets.

- `modular.ipynb`
  - Small modularization experiment.

- `engine/rigetti_engine.py`
  - PyQuil circuit builder with RX initialization, normalized weighted phase rotations, and a `scale_factor` parameter for folding-style experiments.

- `engine/qiskit_engine.py`
  - Qiskit circuit builder mirroring the same circuit structure for cross-SDK experimentation.

- `utils/metrics.py`
  - Utility functions for Jain's fairness index, fast ZZ expectation, and CVaR-style cut-energy estimation.

- `MPES_Rigetti_Master_CVAR_Final.db`
  - Optuna SQLite study database with 30 completed trials.

### Current Limitations

- This was a proposed strategy, not the final team submission.
- `main_benchmark.py` is still a draft skeleton and is not yet a complete reproducible benchmark.
- Some code still reflects an early modularization pass, including draft import paths and placeholder variables.
- The notebook should be treated as an experiment log rather than a polished end-to-end run.
- Deterministic seeds, repeated runs, and stronger classical baselines would be needed for a more defensible empirical comparison.
- PyQuil execution requires a working QVM/quilc or Rigetti QCS-compatible setup.

## Proposed Pipeline

The proposed execution flow was:

```text
Load MPES graph
  -> extract light-cone subgraphs
  -> group isomorphic subgraphs
  -> select representative subgraph
  -> optimize QAOA parameters with Optuna
  -> estimate local ZZ correlations
  -> build quantum-preconditioned graph
  -> run classical Max-Cut heuristic on the preconditioned graph
  -> evaluate assignment on the original MPES graph
  -> report cut value, runtime, trials, fairness, and stability metrics
```

## Installation

The notebooks and scripts use Python scientific computing packages, Optuna, NetworkX, and quantum SDKs.

```bash
python -m pip install numpy scipy networkx pandas matplotlib optuna qiskit qiskit-aer pyquil
```

PyQuil notebooks call `get_qc(f"{m}q-qvm")`, so a working local QVM/quilc or Rigetti QCS-compatible setup is required for PyQuil execution.

## Current Usage

At the current development stage, the proposed strategy is documented in the main notebook:

```text
1. Open `novelQAOA proposed strategy.ipynb`.
2. Review the staged workflow: graph loading, light-cone decomposition, standard QAOA, Optuna-CVaR optimization, parallel ZNE-style evaluation, and fairness analysis.
3. Treat the notebook as a proposed strategy record, not as the final adopted team solution.
```

The file `main_benchmark.py` is a draft entry point and should be completed before it is used as the official reproducible benchmark script.

## Contribution Framing

### Main Novelty

The main novelty is pipeline integration: combining light-cone decomposition, QAOA-derived local correlations, graph preconditioning, Optuna parameter search, and parallel subgraph execution for the MPES weighted Max-Cut task.

### Applied Novelty

The applied novelty is adapting quantum-informed preconditioning to an energy-grid MPES setting and evaluating candidate assignments on the original grid weights.

### Engineering Contribution

The engineering contribution is the construction of a resumable and parallelizable experimental workflow:

- Optuna SQLite storage for experiment continuation.
- CPU-parallel subgraph and ZNE-style evaluations.
- Modular circuit builders for Rigetti/PyQuil and Qiskit-style experimentation.
- Separate metric utilities for fairness, ZZ correlation, and CVaR objective evaluation.

### Future Work

- Validate selected circuits on Rigetti hardware if QPU access is available.
- Compare against stronger classical baselines across multiple seeds.
- Add confidence intervals for cut value and runtime.
- Extend the QAOA depth beyond `p=1`.
- Formalize the ZNE experiment with hardware or calibrated noise models.
- Replace exploratory notebook cells with a single reproducible CLI pipeline.

## Limitations

This repository should be read as a hackathon research prototype and contribution record. The current implementation demonstrates a plausible hybrid workflow, but it was not the final team solution and it does not establish quantum advantage. Any performance claim should be reported as an empirical result under the specific simulator, QVM, shot count, graph instance, and classical baseline used.

## References

[1] E. Farhi, J. Goldstone, and S. Gutmann, "A Quantum Approximate Optimization Algorithm," arXiv:1411.4028, 2014. Available: https://arxiv.org/abs/1411.4028

[2] M. Dupont, T. Oberoi, and B. Sundar, "Optimization via Quantum Preconditioning," arXiv:2502.18570, 2025. Available: https://arxiv.org/abs/2502.18570

[3] R. Jain, D. M. Chiu, and W. R. Hawe, "A Quantitative Measure of Fairness and Discrimination for Resource Allocation in Shared Computer Systems," DEC Research Report TR-301, 1984. Available: https://www.cs.wustl.edu/~jain/papers/ftp/fairness.pdf
