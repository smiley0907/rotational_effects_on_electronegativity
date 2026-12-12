import pandas as pd
import numpy as np

# Collect all 12 VQE results
vqe_results = {
    0: vqe_result_6q_0,
    30: vqe_result_6q_30,
    60: vqe_result_6q_60,
    90: vqe_result_6q_90,
    120: vqe_result_6q_120,
    150: vqe_result_6q_150,
    180: vqe_result_6q_180,
    210: vqe_result_6q_210,
    240: vqe_result_6q_240,
    270: vqe_result_6q_270,
    300: vqe_result_6q_300,
    330: vqe_result_6q_330
}

# Retrieve exact electronic energies
exact_lookup = exact_df_6q.set_index("Angle")[
    "Electronic_Energy_Ha"
]

records = []

for angle, result in vqe_results.items():

    exact_energy = float(exact_lookup.loc[angle])
    vqe_energy = float(np.real(result.eigenvalue))

    error_ha = abs(vqe_energy - exact_energy)

    records.append({
        "Angle": angle,
        "Exact_Energy_Ha": exact_energy,
        "VQE_Energy_Ha": vqe_energy,
        "Absolute_Error_Ha": error_ha,
        "Error_kcal_mol": error_ha * 627.509474,
        "Evaluations": 150
    })

vqe_final_df = pd.DataFrame(records).sort_values("Angle")

display(vqe_final_df.round(8))

print("\nOVERALL VQE ACCURACY")
print("--------------------")
print("Mean error:",
      vqe_final_df["Error_kcal_mol"].mean(),
      "kcal/mol")

print("Maximum error:",
      vqe_final_df["Error_kcal_mol"].max(),
      "kcal/mol")

print("Minimum error:",
      vqe_final_df["Error_kcal_mol"].min(),
      "kcal/mol")

print("Angles below 1 kcal/mol:",
      (vqe_final_df["Error_kcal_mol"] < 1).sum(),
      "out of 12")

print("Total VQE evaluations:",
      vqe_final_df["Evaluations"].sum())
