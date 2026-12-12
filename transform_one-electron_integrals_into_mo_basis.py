# Transform one-electron integrals into MO basis

C = mf.mo_coeff

h1_mo = C.T @ h_core @ C

# Two-electron integrals are already in MO basis
h2_mo = eri

print("One-electron MO integrals:", h1_mo.shape)
print("Two-electron MO integrals:", h2_mo.shape)

print("\nOne-electron integral sample:")
print(h1_mo[:5, :5])

print("\nTwo-electron integral sample:")
print(h2_mo[:2, :2, :2, :2])

print("\nIntegral transformation completed.")
