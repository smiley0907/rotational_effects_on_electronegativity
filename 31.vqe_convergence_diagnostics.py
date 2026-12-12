import numpy as np

history = np.array(continued_history_0)

print("VQE CONVERGENCE DIAGNOSTICS")
print("===========================")

print("Total evaluations:", len(history))

for window in [100, 250, 500]:
    recent = history[-window:]

    print(f"\nLast {window} evaluations:")
    print(f"Best energy: {np.min(recent):.12f} Ha")
    print(f"First energy: {recent[0]:.12f} Ha")
    print(f"Energy improvement: "
          f"{(recent[0] - np.min(recent)) * 627.509:.8f} kcal/mol")

print("\nOverall best electronic energy:",
      f"{np.min(history):.12f} Ha")
