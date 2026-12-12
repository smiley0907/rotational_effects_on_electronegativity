import matplotlib.pyplot as plt

plt.figure(figsize=(10, 5))

plt.plot(
    comparison_df["Angle"],
    comparison_df["Exact_Total_Energy_Ha_8Q"],
    marker="o",
    label="8-qubit model"
)

plt.plot(
    comparison_df["Angle"],
    comparison_df["Exact_Total_Energy_Ha_6Q"],
    marker="s",
    linestyle="--",
    label="6-qubit model"
)

plt.xlabel("C-C-O-H Dihedral Angle (degrees)")
plt.ylabel("Total Energy (Hartree)")
plt.title("Ethanol Rotational Energy: 6-Qubit vs 8-Qubit Models")
plt.xticks(range(0, 360, 30))
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
