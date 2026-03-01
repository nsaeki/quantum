import math
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator


def run(theta: float, do_corrections: bool, shots: int = 20000):
    qc = QuantumCircuit(3, 3)

    # |psi> を q0 に用意
    qc.ry(theta, 0)

    # Bellペア (q1-q2)
    qc.h(1)
    qc.cx(1, 2)

    # Bell測定 (q0-q1)
    qc.cx(0, 1)
    qc.h(0)
    qc.measure(0, 0)  # c0
    qc.measure(1, 1)  # c1

    if do_corrections:
        # m1==1 -> X, m0==1 -> Z
        with qc.if_test((qc.clbits[1], 1)):
            qc.x(2)
        with qc.if_test((qc.clbits[0], 1)):
            qc.z(2)

    # q2 を測る（c2）
    qc.measure(2, 2)

    backend = AerSimulator()
    tqc = transpile(qc, backend)
    counts = backend.run(tqc, shots=shots).result().get_counts()

    # Qiskitのget_countsは「左が一番大きい古典ビット番号」になりやすいので、
    # この回路だと文字列の左端が c2（=q2の測定）になる前提で集計する。
    # もし逆だったら、s[-1] を見るように変えればよい（後述）。
    zero = sum(v for s, v in counts.items() if s[0] == "0")
    one = shots - zero
    p0 = zero / shots
    p1 = one / shots
    return qc, counts, p0, p1


def main():
    theta = 0.7
    shots = 20000

    qc1, counts1, p0_ok, p1_ok = run(theta, do_corrections=True, shots=shots)
    qc2, counts2, p0_ng, p1_ng = run(theta, do_corrections=False, shots=shots)

    exp0 = math.cos(theta / 2) ** 2
    exp1 = math.sin(theta / 2) ** 2

    print("=== with corrections ===")
    print(qc1.draw())
    print("P(q2=0), P(q2=1) =", p0_ok, p1_ok)
    print("Expected          =", exp0, exp1)
    print()

    print("=== without corrections ===")
    print(qc2.draw())
    print("P(q2=0), P(q2=1) =", p0_ng, p1_ng)
    print("(typically ~0.5, ~0.5 in Z basis)")
    print()

    # 生countsも見たい場合（必要なら）
    # print(counts1)
    # print(counts2)


if __name__ == "__main__":
    main()
