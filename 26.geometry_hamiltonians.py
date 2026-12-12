from qiskit_nature.second_q.drivers import PySCFDriver
from qiskit_nature.units import DistanceUnit

from qiskit_nature.second_q.transformers import ActiveSpaceTransformer
from qiskit_nature.second_q.mappers import JordanWignerMapper

import numpy as np

selected_mos = [11, 12, 13, 14]

geometry_hamiltonians = {}

for item in sorted(geometries, key=lambda x: x["angle"]):

    angle = item["angle"]
    mol = item["mol"]

    # Reconstruct geometry in Angstrom
    atom_lines = []

    coords = mol.atom_coords(unit="Angstrom")

    for i in range(mol.natm):
        symbol = mol.atom_symbol(i)
        x, y, z = coords[i]

        atom_lines.append(
            f"{symbol} {x:.12f} {y:.12f} {z:.12f}"
        )

    # Generate electronic structure problem
    driver = PySCFDriver(
        atom=atom_lines,
        basis="sto3g",
        charge=0,
        spin=0,
        unit=DistanceUnit.ANGSTROM
    )

    full_problem = driver.run()

    # Explicitly select the same active orbitals
    transformer = ActiveSpaceTransformer(
        num_electrons=4,
        num_spatial_orbitals=4,
        active_orbitals=selected_mos
    )

    active_problem_angle = transformer.transform(full_problem)

    # Map to qubits
    mapper = JordanWignerMapper()

    fermionic_op = (
        active_problem_angle.hamiltonian.second_q_op()
    )

    qubit_op = mapper.map(fermionic_op)

    geometry_hamiltonians[angle] = {
        "problem": active_problem_angle,
        "hamiltonian": qubit_op
    }

    print(
        f"Angle: {angle:3d}° | "
        f"Qubits: {qubit_op.num_qubits} | "
        f"Pauli terms: {len(qubit_op)}"
    )

print("\nTotal Hamiltonians constructed:",
      len(geometry_hamiltonians))
