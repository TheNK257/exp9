# Implement Quantum Fourier Transforms and Shor's Algorithm

import random
import math
from qiskit import Aer
from qiskit.algorithms import Shor


# --- Classical GCD Function ---
def gcd(a, b):
    while b:
        a, b = b, a % b
    return abs(a)


# --- Classical Order Finding ---
def order_find_classical(a, N):
    if gcd(a, N) != 1:
        return None
    val = 1
    for r in range(1, N):
        val = (val * a) % N
        if val == 1:
            return r
    return None


# --- Classical Shor’s Algorithm (Fallback) ---
def shor_classical(N):
    if N % 2 == 0:
        return 2, N // 2
    for _ in range(20):
        a = random.randrange(2, N - 1)
        g = gcd(a, N)
        if g > 1:
            return g, N // g
        r = order_find_classical(a, N)
        if r and r % 2 == 0:
            x = pow(a, r // 2, N)
            if x not in (1, N - 1):
                return gcd(x + 1, N), gcd(x - 1, N)
    return None


# --- Quantum Shor’s Algorithm using Qiskit ---
def try_qiskit_shor(N):
    backend = Aer.get_backend('aer_simulator')
    return Shor().factor(N, backend=backend)


# --- Main Execution ---
if __name__ == "__main__":
    for N in [15, 21, 33]:
        print(f"\nFactoring {N}")
        print("Qiskit result:", try_qiskit_shor(N))
