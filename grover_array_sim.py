import math

def grover_simulation(N, marked_indices, threshold=0.5, max_iterations=1000):
    amplitudes = [1 / math.sqrt(N)] * N
    history = []

    for iteration in range(max_iterations + 1):
        successprobability = sum(amplitudes[i] ** 2 for i in marked_indices)
        mean_amplitude = sum(amplitudes) / N
        history.append((iteration, successprobability, mean_amplitude))

        if successprobability > threshold:
            return history, amplitudes

        # Oracle step: flip the phase of marked states
        for idx in marked_indices:
            amplitudes[idx] = -amplitudes[idx]

        # Diffusion step: inversion about the mean
        mean_amplitude = sum(amplitudes) / N
        amplitudes = [2 * mean_amplitude - a for a in amplitudes]

    return history, amplitudes


def run_case(N, M):
    marked_indices = list(range(M))   # choose first M states as marked
    history, final_amplitudes = grover_simulation(N, marked_indices)

    crossing_iteration = history[-1][0]
    final_probability = history[-1][1]

    print(f"Case N={N}, M={M}")
    print(f"marked indices: {marked_indices}")
    print("Iteration | Success Probability")
    print("-" * 34)
    for iteration, prob, _ in history:
        print(f"{iteration:9d} | {prob:.12f}")
    print("-" * 34)
    print(f"first iteration with success probability > 0.5: {crossing_iteration}")
    print(f"Probability at that iteration: {final_probability:.12f}")
    print()


if __name__ == "__main__":
    run_case(64, 1)
    run_case(1024, 1)
    run_case(1024, 4)