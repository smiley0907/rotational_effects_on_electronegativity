# Consolidated frontier orbital contributions

frontier_orbitals = [10, 11, 12, 13, 14, 15]

summary = []

for orbital in frontier_orbitals:

    coeff = mf.mo_coeff[:, orbital]

    for ao_index, label in enumerate(ao_labels):

        summary.append({
            "MO": orbital,
            "AO": label,
            "Contribution (%)": coeff[ao_index]**2 * 100
        })

summary_df = pd.DataFrame(summary)

# Display top 10 AO contributions per orbital
for orbital in frontier_orbitals:

    print(f"\n========== MO {orbital} ==========")

    display(
        summary_df[
            summary_df["MO"] == orbital
        ].sort_values(
            "Contribution (%)",
            ascending=False
        ).head(10).round(3)
    )
