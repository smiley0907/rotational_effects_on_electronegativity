import numpy as np

hamiltonian_difference = (
    explicit_qubit_hamiltonian - reduced_qubit_hamiltonian
)

print("HAMILTONIAN CONSISTENCY CHECK")
print("=============================")

print("Explicit Hamiltonian terms:",
      len(explicit_qubit_hamiltonian))

print("Previous Hamiltonian terms:",
      len(reduced_qubit_hamiltonian))

print("Maximum coefficient difference:",
      np.max(np.abs(hamiltonian_difference.coeffs))
      if len(hamiltonian_difference) > 0 else 0.0)

print("Hamiltonians equivalent:",
      len(hamiltonian_difference) == 0)
