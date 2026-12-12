# Inspect AO contributions to frontier molecular orbitals

import pandas as pd
import numpy as np

ao_labels = mol.ao_labels()
mo_coeff = mf.mo_coeff

frontier_orbitals = [10, 11, 12, 13, 14, 15]

contributions = []

for orbital in frontier_orbitals:

    coeff = mo_coeff[:, orbital]

    for ao_index, label in enumerate(ao_labels):

        contributions.append({
            "Orbital": orbital,
            "AO Label": label,
            "Coefficient": coeff[ao_index],
            "Coefficient Squared": coeff[ao_index] ** 2
        })

contribution_df = pd.DataFrame(contributions)

for orbital in frontier_orbitals:

    print(f"\nMO {orbital}")

    display(
        contribution_df[
            contribution_df["Orbital"] == orbital
        ].sort_values(
            "Coefficient Squared",
            ascending=False
        ).head(8)
    )
