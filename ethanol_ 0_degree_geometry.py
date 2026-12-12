import qiskit
import qiskit_nature
import pyscf

print("Qiskit:", qiskit.__version__)
print("Qiskit Nature:", qiskit_nature.__version__)
print("PySCF:", pyscf.__version__)

import numpy as np
from pyscf import gto, scf, ao2mo

# Load ethanol 0-degree geometry
xyz_file = geometry_dir / "ethanol_000.xyz"

lines = xyz_file.read_text().splitlines()

atoms = [
    (p[0], tuple(map(float, p[1:4])))
    for p in (line.split() for line in lines[2:])
]

# Build molecular system
mol = gto.M(
    atom=atoms,
    basis="sto-3g",
    unit="Angstrom",
    charge=0,
    spin=0,
    verbose=0
)

# Hartree-Fock calculation
mf = scf.RHF(mol).run()

# One-electron integrals
h_core = mf.get_hcore()

# Two-electron integrals
eri = ao2mo.kernel(mol, mf.mo_coeff)
eri = ao2mo.restore(1, eri, mol.nao_nr())

# Molecular information
print("Number of electrons:", mol.nelectron)
print("Number of spatial orbitals:", mol.nao_nr())
print("One-electron integral shape:", h_core.shape)
print("Two-electron integral shape:", eri.shape)
print("HF energy:", mf.e_tot, "Hartree")
