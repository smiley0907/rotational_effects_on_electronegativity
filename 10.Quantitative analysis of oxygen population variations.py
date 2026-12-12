# Quantitative analysis of oxygen population variations

variation_results = []

for mo in oxygen_pivot.columns:

    values = oxygen_pivot[mo] * 100

    variation_results.append({
        "MO": mo,
        "Minimum (%)": values.min(),
        "Maximum (%)": values.max(),
        "Range (%)": values.max() - values.min(),
        "Standard Deviation (%)": values.std()
    })

variation_df = pd.DataFrame(variation_results)

display(variation_df.round(4))

# Identify the most rotation-sensitive orbital
most_sensitive = variation_df.loc[
    variation_df["Range (%)"].idxmax()
]

print("\nMost rotation-sensitive orbital:")
print(most_sensitive)
