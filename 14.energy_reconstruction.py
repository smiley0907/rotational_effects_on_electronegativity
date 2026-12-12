
print("COMPLETE ENERGY RECONSTRUCTION")
print("==============================")

constants = active_problem.hamiltonian.constants

constant_total = sum(
    float(value) for value in constants.values()
)

print("\nEnergy constants:")
for name, value in constants.items():
    print(f"{name}: {float(value):.12f} Ha")

print("\nActive-space eigenvalue:",
      f"{exact_energy:.12f} Ha")

total_energy = exact_energy + constant_total

print("\nTotal reconstructed molecular energy:")
print(f"{total_energy:.12f} Ha")

print("\nFull-space Hartree-Fock reference:")
print(f"{mf.e_tot:.12f} Ha")

print("\nEnergy difference from HF:")
print(f"{total_energy - mf.e_tot:.12f} Ha")
