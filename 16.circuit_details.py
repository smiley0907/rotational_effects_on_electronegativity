from qiskit_nature.second_q.circuit.library import HartreeFock, UCCSD

# Build Hartree-Fock reference state
hf_state = HartreeFock(
    num_spatial_orbitals=6,
    num_particles=(3, 3),
    qubit_mapper=mapper
)

# Build UCCSD variational circuit
vqe_circuit = UCCSD(
    num_spatial_orbitals=6,
    num_particles=(3, 3),
    qubit_mapper=mapper,
    initial_state=hf_state,
    reps=1
)

print("VQE CIRCUIT DETAILS")
print("===================")
print("Number of qubits:", vqe_circuit.num_qubits)
print("Number of parameters:", vqe_circuit.num_parameters)
print("Circuit depth:", vqe_circuit.depth())
print("Circuit operations:", vqe_circuit.count_ops())
