from qiskit_nature.second_q.transformers import ActiveSpaceTransformer
from qiskit_nature.second_q.mappers import JordanWignerMapper

# Explicitly select the four tracked molecular orbitals
selected_mos = [11, 12, 13, 14]

explicit_transformer = ActiveSpaceTransformer(
    num_electrons=4,
    num_spatial_orbitals=4,
    active_orbitals=selected_mos
)

# Transform the original ethanol electronic structure problem
explicit_problem = explicit_transformer.transform(problem)

# Construct the corresponding qubit Hamiltonian
explicit_mapper = JordanWignerMapper()

explicit_fermionic_hamiltonian = (
    explicit_problem.hamiltonian.second_q_op()
)

explicit_qubit_hamiltonian = explicit_mapper.map(
    explicit_fermionic_hamiltonian
)

print("EXPLICIT ACTIVE ORBITAL SELECTION")
print("=================================")
print("Selected spatial orbitals:", selected_mos)
print("Active electrons:", explicit_problem.num_particles)
print("Spatial orbitals:", explicit_problem.num_spatial_orbitals)
print("Spin orbitals:", 2 * explicit_problem.num_spatial_orbitals)
print("Qubits:", explicit_qubit_hamiltonian.num_qubits)
print("Pauli terms:", len(explicit_qubit_hamiltonian))
print("Energy constants:", explicit_problem.hamiltonian.constants)
