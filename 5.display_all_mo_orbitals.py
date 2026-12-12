# Display all molecular orbitals

pd.set_option("display.max_rows", None)

orbital_data["Frontier Region"] = orbital_data["Orbital"].apply(
    lambda x: (
        "HOMO" if x == 12
        else "LUMO" if x == 13
        else "Near HOMO" if x in [10, 11]
        else "Near LUMO" if x in [14, 15, 16]
        else ""
    )
)

display(orbital_data)

print("\nHOMO orbital:", np.where(mf.mo_occ > 0)[0][-1])
print("LUMO orbital:", np.where(mf.mo_occ == 0)[0][0])
print("Total spatial orbitals:", mol.nao_nr())
