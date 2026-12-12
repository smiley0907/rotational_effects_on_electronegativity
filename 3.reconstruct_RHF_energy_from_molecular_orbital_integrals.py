# Reconstruct RHF energy from molecular-orbital integrals

n_electrons = mol.nelectron
n_occupied = n_electrons // 2

E_one = 0.0
E_two = 0.0

for i in range(n_occupied):
    E_one += 2.0 * h1_mo[i, i]

    for j in range(n_occupied):
        coulomb = eri[i, i, j, j]
        exchange = eri[i, j, j, i]

        E_two += 2.0 * coulomb - exchange

E_electronic = E_one + E_two
E_nuclear = mol.energy_nuc()

E_reconstructed = E_electronic + E_nuclear

print("One-electron energy:", E_one)
print("Two-electron energy:", E_two)
print("Nuclear repulsion:", E_nuclear)

print("\nOriginal HF energy:", mf.e_tot)
print("Reconstructed HF energy:", E_reconstructed)

print(
    "Absolute difference:",
    abs(mf.e_tot - E_reconstructed),
    "Hartree"
)
