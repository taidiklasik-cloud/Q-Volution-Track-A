import optuna
from engines.rigetti_engine import RigettiEngine
from engines.qiskit_engine import QiskitEngine
from utils.metrics import calculate_jains_index

def run_experiment(engine_type="rigetti"):
    # Gunakan SQLite untuk "Resume Task"
    storage = f"sqlite:///MPES_{engine_type}_Master.db"
    study = optuna.create_study(storage=storage, load_if_exists=True, direction="minimize")
    
    # Logika eksekusi pipeline...
    # (Panggil engine.build_circuit dan hitung metrik)
    
    return {
        "score": final_mpes,
        "time": compute_time,
        "fairness": calculate_jains_index(correlations)
    }

# Eksekusi Benchmark
results_rigetti = run_experiment("rigetti")
results_qiskit = run_experiment("qiskit")