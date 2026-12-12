from qiskit_nature.second_q.drivers import PySCFDriver
from qiskit_nature.second_q.transformers import ActiveSpaceTransformer
from qiskit_nature.second_q.mappers import JordanWignerMapper
from qiskit_nature.units import DistanceUnit
from qiskit_algorithms import NumPyMinimumEigensolver
import numpy as np
import pandas as pd

# Store new 6-qubit results separately
geometry_hamiltonians_6q = {}
exact_results_6q = []

mapper_6q = JordanWignerMapper()

for geometry in geometries:

    angle = geometry["angle"]
    mol = geometry["mol"]

    # Extract geometry in Angstrom
    coords = mol.atom_coords(unit="Ang")

    atom_geometry = "\n".join(
        f"{mol.atom_symbol(i)} "
        f"{coords[i][0]:.10f} "
        f"{coords[i][1]:.10f} "
        f"{coords[i][2]:.10f}"
        for i in range(mol.natm)
    )

    # Reconstruct molecular problem
    driver = PySCFDriver(
        atom=atom_geometry,
        basis="sto3g",
        charge=0,
        spin=0,
        unit=DistanceUnit.ANGSTROM
    )

    full_problem = driver.run()

    # Same reduced active space at every angle
    transformer = ActiveSpaceTransformer(
        num_electrons=(2, 2),
        num_spatial_orbitals=3,
        active_orbitals=[11, 12, 13]
    )

    active_problem = transformer.transform(full_problem)

    # Construct 6-qubit Hamiltonian
    qubit_hamiltonian = mapper_6q.map(
        active_problem.hamiltonian.second_q_op()
    ).simplify(atol=1e-10)

    # Exact diagonalization
    solver = NumPyMinimumEigensolver()
    result = solver.compute_minimum_eigenvalue(qubit_hamiltonian)

    electronic_energy = float(np.real(result.eigenvalue))

    constants = sum(
        active_problem.hamiltonian.constants.values()
    )

    total_energy = electronic_energy + constants

    # Preserve each angle's Hamiltonian and problem
    geometry_hamiltonians_6q[angle] = {
        "problem": active_problem,
        "hamiltonian": qubit_hamiltonian
    }

    exact_results_6q.append({
        "Angle": angle,
        "Electronic_Energy_Ha": electronic_energy,
        "Energy_Constants_Ha": constants,
        "Exact_Total_Energy_Ha": total_energy,
        "Qubits": qubit_hamiltonian.num_qubits,
        "Pauli_Terms": len(qubit_hamiltonian)
    })

    print(
        f"{angle:3d}° | "
        f"{qubit_hamiltonian.num_qubits} qubits | "
        f"{len(qubit_hamiltonian):3d} Pauli terms | "
        f"{total_energy:.9f} Ha"
    )

exact_df_6q = pd.DataFrame(exact_results_6q)

print("\nAll 6-qubit calculations completed.")
display(exact_df_6q)
