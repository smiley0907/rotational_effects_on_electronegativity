
from qiskit_nature.second_q.drivers import PySCFDriver
from qiskit_nature.second_q.transformers import ActiveSpaceTransformer
from qiskit_nature.second_q.mappers import JordanWignerMapper
from qiskit_nature.units import DistanceUnit

# Step 1: Extract ethanol geometry as strings
atom_geometry = []

for i in range(mol.natm):
    symbol = mol.atom_symbol(i)
    x, y, z = mol.atom_coords(unit="Angstrom")[i]

    atom_geometry.append(
        f"{symbol} {x:.10f} {y:.10f} {z:.10f}"
    )

print("Atoms extracted:", len(atom_geometry))

# Step 2: Run PySCF electronic structure driver
driver = PySCFDriver(
    atom=atom_geometry,
    basis="sto3g",
    charge=0,
    spin=0,
    unit=DistanceUnit.ANGSTROM
)

problem = driver.run()

# Step 3: Select active space
transformer = ActiveSpaceTransformer(
    num_electrons=6,
    num_spatial_orbitals=6
)

active_problem = transformer.transform(problem)

# Step 4: Construct fermionic Hamiltonian
second_q_ops = active_problem.second_q_ops()
fermionic_hamiltonian = second_q_ops[0]

# Step 5: Jordan-Wigner mapping
mapper = JordanWignerMapper()

qubit_hamiltonian = mapper.map(
    fermionic_hamiltonian
)

# Step 6: Display results
print("\nACTIVE-SPACE HAMILTONIAN")
print("------------------------")
print("Active electrons:", active_problem.num_particles)
print("Active spatial orbitals:",
      active_problem.num_spatial_orbitals)
print("Number of qubits:", qubit_hamiltonian.num_qubits)
print("Hamiltonian terms:", len(qubit_hamiltonian))
