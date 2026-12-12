# Compare exact energies from both models
comparison_df = pd.merge(
    exact_df[
        ["Angle", "Exact_Total_Energy_Ha"]
    ],
    exact_df_6q[
        ["Angle", "Exact_Total_Energy_Ha"]
    ],
    on="Angle",
    suffixes=("_8Q", "_6Q")
)

# Calculate energy differences
comparison_df["Absolute_Error_Ha"] = abs(
    comparison_df["Exact_Total_Energy_Ha_6Q"]
    - comparison_df["Exact_Total_Energy_Ha_8Q"]
)

comparison_df["Absolute_Error_kcal_mol"] = (
    comparison_df["Absolute_Error_Ha"] * 627.509474
)

display(comparison_df.round(8))

print("\nMean energy difference:",
      comparison_df["Absolute_Error_kcal_mol"].mean(),
      "kcal/mol")

print("Maximum energy difference:",
      comparison_df["Absolute_Error_kcal_mol"].max(),
      "kcal/mol")
