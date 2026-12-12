
print("ENERGY COMPONENT VALIDATION")
print("============================")

print("\nOriginal molecular Hamiltonian constants:")
print(problem.hamiltonian.constants)

print("\nActive-space Hamiltonian constants:")
print(active_problem.hamiltonian.constants)

print("\nNuclear repulsion energy (Ha):")
print(mol.energy_nuc())

print("\nActive-space reference eigenvalue (Ha):")
print(exact_energy)
