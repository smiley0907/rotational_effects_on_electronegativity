import numpy as np
import pandas as pd
from pathlib import Path
from pyscf import gto, scf

geometry_dir = Path.home() / "Downloads" / "ethanol_torsions"

frontier_orbitals = [10, 11, 12, 13, 14, 15]

all_results = []

for xyz_file in sorted(geometry_dir.glob("ethanol_*.xyz")):

    if "reference" in xyz_file.stem:
        continue

    angle = int(xyz_file.stem.split("_")[-1])

    lines = xyz_file.read_text().splitlines()
    atoms = []

    for line in lines[2:]:
        parts = line.split()
        if len(parts) >= 4:
            atoms.append(
                (parts[0], tuple(map(float, parts[1:4])))
            )

    mol_scan = gto.M(
        atom=atoms,
        basis="sto-3g",
        charge=0,
        spin=0,
        unit="Angstrom",
        verbose=0
    )

    mf_scan = scf.RHF(mol_scan)
    mf_scan.conv_tol = 1e-10
    mf_scan.kernel()

    if not mf_scan.converged:
        print("SCF did not converge:", angle)
        continue

    S = mol_scan.intor("int1e_ovlp")
    labels = mol_scan.ao_labels()

    for mo in frontier_orbitals:

        C = mf_scan.mo_coeff[:, mo]
        populations = C * (S @ C)

        atom_populations = {}

        for i, label in enumerate(labels):

            parts = label.split()
            atom = " ".join(parts[:2])

            atom_populations[atom] = (
                atom_populations.get(atom, 0.0)
                + populations[i]
            )

        for atom, population in atom_populations.items():

            all_results.append({
                "Angle": angle,
                "MO": mo,
                "Energy_eV": mf_scan.mo_energy[mo] * 27.211386,
                "Atom": atom,
                "Population": population
            })

population_scan = pd.DataFrame(all_results)

population_scan.to_csv(
    geometry_dir / "ethanol_orbital_population_scan.csv",
    index=False
)

print("Orbital population scan completed.")
display(population_scan.head(20))
