
import numpy as np
from qiskit_algorithms import NumPyMinimumEigensolver

# Exact diagonalization of the reduced Hamiltonian
solver = NumPyMinimumEigensolver()

result = solver.compute_minimum_eigenvalue(
    qubit_hamiltonian
)

exact_energy = result.eigenvalue.real

print("ETHANOL ACTIVE-SPACE REFERENCE ENERGY")
print("-------------------------------------")
print(f"Ground-state electronic energy: {exact_energy:.12f} Ha")
print(f"Energy in eV: {exact_energy * 27.211386:.8f} eV")
