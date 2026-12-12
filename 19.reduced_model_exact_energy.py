from qiskit_algorithms import NumPyMinimumEigensolver

# Exact diagonalization
reduced_exact_solver = NumPyMinimumEigensolver()

reduced_exact_result = (
    reduced_exact_solver.compute_minimum_eigenvalue(
        reduced_qubit_hamiltonian
    )
)

# Reconstruct total energy
reduced_electronic_energy = float(
    reduced_exact_result.eigenvalue.real
)

reduced_constants = sum(
    float(value)
    for value in reduced_problem.hamiltonian.constants.values()
)

reduced_total_energy = (
    reduced_electronic_energy + reduced_constants
)

print("REDUCED MODEL - EXACT ENERGY")
print("============================")
print("Qubits:", reduced_qubit_hamiltonian.num_qubits)
print("Pauli terms:", len(reduced_qubit_hamiltonian))
print("Electronic energy:",
      f"{reduced_electronic_energy:.12f} Ha")
print("Energy constants:",
      f"{reduced_constants:.12f} Ha")
print("Total energy:",
      f"{reduced_total_energy:.12f} Ha")
