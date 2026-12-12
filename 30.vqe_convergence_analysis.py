import numpy as np
import matplotlib.pyplot as plt

exact_electronic_0 = exact_df.loc[
    exact_df["Angle"] == 0,
    "Electronic_Energy_Ha"
].iloc[0]

history = np.array(continued_history_0)

best_history = np.minimum.accumulate(history)

error_history = (
    np.abs(best_history - exact_electronic_0) * 627.509
)

print("VQE CONVERGENCE ANALYSIS")
print("========================")
print("Evaluations:", len(history))
print(f"Initial error: {error_history[0]:.8f} kcal/mol")
print(f"Best error: {error_history.min():.8f} kcal/mol")
print(f"Final best electronic energy: {best_history[-1]:.12f} Ha")

plt.figure(figsize=(10, 5))
plt.plot(error_history)
plt.xlabel("Optimizer evaluation")
plt.ylabel("Best absolute energy error (kcal/mol)")
plt.title("VQE Convergence at 0°")
plt.grid(True)
plt.tight_layout()
plt.show()
