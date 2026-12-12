from qiskit_algorithms import NumPyMinimumEigensolver
import pandas as pd
import numpy as np

exact_results = []

exact_solver = NumPyMinimumEigensolver()

for angle in sorted(geometry_hamiltonians):

    data = geometry_hamiltonians[angle]

    hamiltonian = data["hamiltonian"]
    active_problem_angle = data["problem"]

    # Exact diagonalization
    result = exact_solver.compute_minimum_eigenvalue(
        hamiltonian
    )

    electronic_energy = float(np.real(result.eigenvalue))

    # Add geometry-specific energy constants
    constants = sum(
        float(value)
        for value in active_problem_angle.hamiltonian.constants.values()
    )

    total_energy = electronic_energy + constants

    exact_results.append({
        "Angle": angle,
        "Electronic_Energy_Ha": electronic_energy,
        "Energy_Constants_Ha": constants,
        "Exact_Total_Energy_Ha": total_energy
    })

exact_df = pd.DataFrame(exact_results)

print("EXACT QUANTUM ENERGY PROFILE")
print("============================")

display(exact_df.round(10))

print("\nNumber of exact calculations:", len(exact_df))
print("Minimum energy:",
      exact_df["Exact_Total_Energy_Ha"].min(), "Ha")
print("Maximum energy:",
      exact_df["Exact_Total_Energy_Ha"].max(), "Ha")
