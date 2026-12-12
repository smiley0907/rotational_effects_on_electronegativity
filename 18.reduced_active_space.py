from qiskit_nature.second_q.transformers import ActiveSpaceTransformer
from qiskit_nature.second_q.mappers import JordanWignerMapper

# Define reduced active space
reduced_transformer = ActiveSpaceTransformer(
    num_electrons=4,
    num_spatial_orbitals=4
)

# Transform the original ethanol problem
reduced_problem = reduced_transformer.transform(problem)

# Map reduced Hamiltonian to qubits
reduced_mapper = JordanWignerMapper()

reduced_fermionic_hamiltonian = (
    reduced_problem.hamiltonian.second_q_op()
)

reduced_qubit_hamiltonian = reduced_mapper.map(
    reduced_fermionic_hamiltonian
)

print("REDUCED ACTIVE SPACE")
print("====================")
print("Active electrons:", reduced_problem.num_particles)
print("Spatial orbitals:", reduced_problem.num_spatial_orbitals)
print("Spin orbitals:", 2 * reduced_problem.num_spatial_orbitals)
print("Qubits:", reduced_qubit_hamiltonian.num_qubits)
print("Pauli terms:", len(reduced_qubit_hamiltonian))
print("Energy constants:", reduced_problem.hamiltonian.constants)
