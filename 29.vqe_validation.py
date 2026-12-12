# Continue optimization using the previous best parameters

continued_history_0 = []

def continued_callback_0(eval_count, parameters, energy, metadata):
    continued_history_0.append(float(np.real(energy)))

continued_optimizer_0 = COBYLA(
    maxiter=1500,
    tol=1e-9
)

continued_vqe_solver_0 = VQE(
    estimator=StatevectorEstimator(),
    ansatz=vqe_circuit,
    
    optimizer=continued_optimizer_0,
    initial_point=vqe_result_0.optimal_point,
    callback=continued_callback_0
)

continued_result_0 = (
    continued_vqe_solver_0.compute_minimum_eigenvalue(qubit_op)
)

continued_electronic_0 = float(
    np.real(continued_result_0.eigenvalue)
)

continued_total_0 = continued_electronic_0 + constants_0

continued_error_0 = abs(
    continued_total_0 - exact_total_0
)

print("CONTINUED VQE VALIDATION AT 0 DEGREES")
print("====================================")
print(f"VQE total energy: {continued_total_0:.12f} Ha")
print(f"Exact total energy: {exact_total_0:.12f} Ha")
print(f"Absolute error: {continued_error_0:.12e} Ha")
print(f"Error: {continued_error_0 * 627.509:.8f} kcal/mol")
print("Additional evaluations:",
      continued_result_0.cost_function_evals)
