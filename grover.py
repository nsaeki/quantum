from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator


def phase_oracle_101(qc):
    # |101> にだけ位相 -1 を付ける（CZを組んだ等価実装）
    # 101 のうち 0 のビット(q1)だけXして 111 に揃える
    qc.x(1)
    # 3qubitの位相反転: H-CCX-H で CCZ
    qc.h(2)
    qc.ccx(0, 1, 2)
    qc.h(2)
    qc.x(1)


def diffuser(qc, n):
    # 反転拡散（inversion about the mean）
    for i in range(n):
        qc.h(i)
        qc.x(i)
    qc.h(n - 1)
    qc.mcx(list(range(n - 1)), n - 1)  # multi-controlled X
    qc.h(n - 1)
    for i in range(n):
        qc.x(i)
        qc.h(i)


def main():
    n = 3
    qc = QuantumCircuit(n, n)

    # 初期：一様重ね合わせ
    qc.h(range(n))

    # Grover 1反復
    phase_oracle_101(qc)
    diffuser(qc, n)

    qc.measure(range(n), range(n))

    backend = AerSimulator()
    tqc = transpile(qc, backend)
    counts = backend.run(tqc, shots=5000).result().get_counts()
    print(qc.draw())
    print(counts)


if __name__ == "__main__":
    main()
