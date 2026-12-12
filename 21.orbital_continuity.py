# Inspect orbital continuity for the proposed active space

selected_orbitals = [11, 12, 13, 14]

active_tracking = tracking_df[
    tracking_df["Reference MO"].isin(selected_orbitals)
].copy()

print("ACTIVE ORBITAL TRACKING")
print("=======================")

display(
    active_tracking.sort_values(
        ["Reference MO", "Angle"]
    ).round(6)
)

print("\nOVERLAP SUMMARY")
print("================")

print(
    active_tracking.groupby("Reference MO")["Overlap"]
    .agg(["mean", "min", "max"])
    .round(6)
)
