from qiskit_algorithms import NumPyMinimumEigensolver

exact_solver_6q = NumPyMinimumEigensolver()

exact_result_6q = exact_solver_6q.compute_minimum_eigenvalue(
    hamiltonian_6q
)

electronic_energy_6q = np.real(exact_result_6q.eigenvalue)

energy_constants_6q = sum(
    active_problem_6q.hamiltonian.constants.values()
)

total_energy_6q = electronic_energy_6q + energy_constants_6q

print("6-Qubit Exact Energy Results — 0 degrees")
print("------------------------------------------")
print("Electronic energy:", electronic_energy_6q, "Ha")
print("Energy constants:", energy_constants_6q, "Ha")
print("Total energy:", total_energy_6q, "Ha")
