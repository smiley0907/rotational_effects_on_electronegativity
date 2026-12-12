print("ACTIVE-SPACE ORBITAL INFORMATION")
print("================================")

print("Number of active electrons:",
      sum(active_problem.num_particles))

print("Alpha and beta electrons:",
      active_problem.num_particles)

print("Number of active spatial orbitals:",
      active_problem.num_spatial_orbitals)

print("Number of spin orbitals:",
      2 * active_problem.num_spatial_orbitals)

print("Number of qubits:",
      qubit_hamiltonian.num_qubits)

print("\nMO energies (Hartree):")

for i, energy in enumerate(mf.mo_energy):
    print(f"MO {i:2d}: {energy: .8f}")
