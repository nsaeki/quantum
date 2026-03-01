from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
import numpy as np


def qft(qc, n):
    for j in range(n):
        qc.h(j)
        for k in range(1, n - j):
            qc.cp(np.pi / (2**k), j + k, j)  # controlled phase
    # bit反転（出力順を整える）
    for i in range(n // 2):
        qc.swap(i, n - 1 - i)


def main():
    n = 3
    qc = QuantumCircuit(n, n)

    # 入力例：|5> = |101>
    qc.x(0)
    qc.x(2)

    qft(qc, n)
    qc.measure(range(n), range(n))

    backend = AerSimulator()
    counts = backend.run(transpile(qc, backend), shots=3000).result().get_counts()
    print(qc.draw())
    print(counts)


if __name__ == "__main__":
    main()
