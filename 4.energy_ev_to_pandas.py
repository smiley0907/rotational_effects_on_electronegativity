import pandas as pd

orbital_data = pd.DataFrame({
    "Orbital": range(21),
    "Energy (Hartree)": mf.mo_energy,
    "Energy (eV)": mf.mo_energy * 27.211386,
    "Occupation": mf.mo_occ
})

orbital_data["Type"] = orbital_data["Occupation"].apply(
    lambda x: "Occupied" if x > 0 else "Virtual"
)

print("Total spatial orbitals:", len(orbital_data))
print("Occupied orbitals:", sum(mf.mo_occ > 0))
print("Virtual orbitals:", sum(mf.mo_occ == 0))

display(orbital_data)
