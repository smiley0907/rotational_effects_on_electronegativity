import numpy as np
import pandas as pd

# Atomic orbital overlap matrix
S = mol.intor("int1e_ovlp")

# AO labels
ao_labels = mol.ao_labels()

# Frontier orbitals
frontier_orbitals = [10, 11, 12, 13, 14, 15]

results = []

for mo in frontier_orbitals:

    # Molecular orbital coefficients
    C = mf.mo_coeff[:, mo]

    # Mulliken gross AO populations
    populations = C * (S @ C)

    # Group contributions by atom
    atom_populations = {}

    for i, label in enumerate(ao_labels):

        parts = label.split()
        atom = " ".join(parts[:2])

        atom_populations[atom] = (
            atom_populations.get(atom, 0.0)
            + populations[i]
        )

    for atom, contribution in atom_populations.items():

        results.append({
            "MO": mo,
            "Orbital Energy (eV)": mf.mo_energy[mo] * 27.211386,
            "Atom": atom,
            "Mulliken Population": contribution
        })

mulliken_df = pd.DataFrame(results)

for mo in frontier_orbitals:

    print(f"\n========== MO {mo} ==========")

    display(
        mulliken_df[mulliken_df["MO"] == mo]
        .sort_values(
            "Mulliken Population",
            ascending=False
        ).round(5)
    )
