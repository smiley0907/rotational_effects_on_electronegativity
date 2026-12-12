print("ACTIVE SPACE SELECTION CHECK")
print("============================")

print("Original spatial orbitals:", problem.num_spatial_orbitals)
print("Original electrons:", problem.num_particles)

print("\nReduced spatial orbitals:",
      reduced_problem.num_spatial_orbitals)

print("Reduced electrons:",
      reduced_problem.num_particles)

print("\nTransformer configuration:")
print(reduced_transformer)
