# Define 4 active electrons in 3 spatial orbitals
active_transformer_6q = ActiveSpaceTransformer(
    num_electrons=(2, 2),
    num_spatial_orbitals=3,
    active_orbitals=[11, 12, 13]
)

# Transform the molecular problem
active_problem_6q = active_transformer_6q.transform(
    full_problem_6q
)

# Map the Hamiltonian to qubits
mapper_6q = JordanWignerMapper()

hamiltonian_6q = mapper_6q.map(
    active_problem_6q.hamiltonian.second_q_op()
).simplify(atol=1e-10)

print("6-qubit Hamiltonian constructed")
print("Active electrons:", (2, 2))
print("Spatial orbitals:", 3)
print("Qubits:", hamiltonian_6q.num_qubits)
print("Pauli terms:", len(hamiltonian_6q))
print("Hamiltonian constants:",
      active_problem_6q.hamiltonian.constants)
