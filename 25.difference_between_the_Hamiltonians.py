import numpy as np

# Simplify the difference between the Hamiltonians
hamiltonian_difference = (
    explicit_qubit_hamiltonian - reduced_qubit_hamiltonian
).simplify(atol=1e-10)

print("HAMILTONIAN DIFFERENCE DIAGNOSTICS")
print("=================================")

print("Previous transformer settings:")
print(vars(reduced_transformer))

print("\nExplicit transformer settings:")
print(vars(explicit_transformer))

print("\nNumber of differing Pauli terms:",
      len(hamiltonian_difference))

print("\nLargest coefficient differences:")

if len(hamiltonian_difference) > 0:
    order = np.argsort(
        np.abs(hamiltonian_difference.coeffs)
    )[::-1]

    for i in order[:10]:
        print(
            hamiltonian_difference.paulis[i],
            float(np.real(hamiltonian_difference.coeffs[i]))
        )

print("\nPrevious energy constants:")
print(reduced_problem.hamiltonian.constants)

print("\nExplicit energy constants:")
print(explicit_problem.hamiltonian.constants)
