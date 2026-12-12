import numpy as np

from qiskit.primitives import StatevectorEstimator
from qiskit_nature.second_q.circuit.library import HartreeFock, UCCSD
from qiskit_algorithms import VQE
from qiskit_algorithms.optimizers import COBYLA

# Hartree-Fock reference state
reduced_hf_state = HartreeFock(
    num_spatial_orbitals=4,
    num_particles=(2, 2),
    qubit_mapper=reduced_mapper
)

# UCCSD variational circuit
reduced_vqe_circuit = UCCSD(
    num_spatial_orbitals=4,
    num_particles=(2, 2),
    qubit_mapper=reduced_mapper,
    initial_state=reduced_hf_state,
    reps=1
)

print("REDUCED VQE CIRCUIT")
print("===================")
print("Qubits:", reduced_vqe_circuit.num_qubits)
print("Parameters:", reduced_vqe_circuit.num_parameters)

# Configure VQE
reduced_estimator = StatevectorEstimator()
reduced_history = []

def reduced_callback(eval_count, parameters, energy, metadata):
    reduced_history.append(float(np.real(energy)))

reduced_optimizer = COBYLA(maxiter=200, tol=1e-6)

reduced_vqe_solver = VQE(
    estimator=reduced_estimator,
    ansatz=reduced_vqe_circuit,
    optimizer=reduced_optimizer,
    initial_point=np.zeros(reduced_vqe_circuit.num_parameters),
    callback=reduced_callback
)

# Execute VQE
reduced_vqe_result = reduced_vqe_solver.compute_minimum_eigenvalue(
    reduced_qubit_hamiltonian
)

# Reconstruct total energy
reduced_vqe_electronic = float(
    np.real(reduced_vqe_result.eigenvalue)
)

reduced_vqe_total = (
    reduced_vqe_electronic + reduced_constants
)

# Calculate VQE error
reduced_vqe_error = abs(
    reduced_vqe_total - reduced_total_energy
)

print("\nREDUCED VQE RESULTS")
print("===================")
print("VQE electronic energy:",
      f"{reduced_vqe_electronic:.12f} Ha")
print("VQE total energy:",
      f"{reduced_vqe_total:.12f} Ha")
print("Exact reference energy:",
      f"{reduced_total_energy:.12f} Ha")
print("Absolute energy error:",
      f"{reduced_vqe_error:.12e} Ha")
print("Optimizer evaluations:", len(reduced_history))
