import numpy as np

from qiskit.primitives import StatevectorEstimator
from qiskit_nature.second_q.circuit.library import HartreeFock, UCCSD
from qiskit_algorithms import VQE
from qiskit_algorithms.optimizers import COBYLA

# Select the 0-degree Hamiltonian
angle = 0
data = geometry_hamiltonians[angle]

active_problem_angle = data["problem"]
qubit_op = data["hamiltonian"]

mapper = JordanWignerMapper()

# Hartree-Fock reference state
hf_state = HartreeFock(
    num_spatial_orbitals=4,
    num_particles=(2, 2),
    qubit_mapper=mapper
)

# UCCSD quantum circuit
vqe_circuit = UCCSD(
    num_spatial_orbitals=4,
    num_particles=(2, 2),
    qubit_mapper=mapper,
    initial_state=hf_state
)

print("VQE CIRCUIT")
print("===========")
print("Qubits:", vqe_circuit.num_qubits)
print("Parameters:", vqe_circuit.num_parameters)

# Track optimization progress
vqe_history_0 = []

def callback_0(eval_count, parameters, energy, metadata):
    vqe_history_0.append(float(np.real(energy)))

# Configure VQE
optimizer_0 = COBYLA(maxiter=500, tol=1e-8)

vqe_solver_0 = VQE(
    estimator=StatevectorEstimator(),
    ansatz=vqe_circuit,
    optimizer=optimizer_0,
    callback=callback_0
)

# Execute VQE
vqe_result_0 = vqe_solver_0.compute_minimum_eigenvalue(qubit_op)

# Add geometry-specific constants
constants_0 = sum(
    float(value)
    for value in active_problem_angle.hamiltonian.constants.values()
)

vqe_electronic_0 = float(np.real(vqe_result_0.eigenvalue))
vqe_total_0 = vqe_electronic_0 + constants_0

exact_total_0 = exact_df.loc[
    exact_df["Angle"] == angle,
    "Exact_Total_Energy_Ha"
].iloc[0]

error_0 = abs(vqe_total_0 - exact_total_0)

print("\nVQE VALIDATION AT 0 DEGREES")
print("===========================")
print(f"VQE electronic energy: {vqe_electronic_0:.12f} Ha")
print(f"VQE total energy:      {vqe_total_0:.12f} Ha")
print(f"Exact total energy:    {exact_total_0:.12f} Ha")
print(f"Absolute error:        {error_0:.12e} Ha")
print(f"Error:                 {error_0 * 627.509:.8f} kcal/mol")
print("Optimizer evaluations:", vqe_result_0.cost_function_evals)
