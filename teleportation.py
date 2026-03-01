import math
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator


def main():
    # q0: 転送したい状態 |psi>
    # q1-q2: Bellペア, q2 が受信側
    # c0,c1: Bell測定結果 / c2: 受信した q2 の測定
    qc = QuantumCircuit(3, 3)

    # 例: |psi> = RY(theta)|0>
    theta = 0.7
    qc.ry(theta, 0)

    # Bellペア生成（q1-q2）
    qc.h(1)
    qc.cx(1, 2)

    # Bell測定（q0-q1）
    qc.cx(0, 1)
    qc.h(0)
    qc.measure(0, 0)  # m0
    qc.measure(1, 1)  # m1

    # 条件付き補正（m1==1 なら X、m0==1 なら Z）
    with qc.if_test((qc.clbits[1], 1)):
        qc.x(2)
    with qc.if_test((qc.clbits[0], 1)):
        qc.z(2)

    # 受信側を測って確認（Z基底）
    qc.measure(2, 2)

    print(qc.draw())

    backend = AerSimulator()
    tqc = transpile(qc, backend)
    counts = backend.run(tqc, shots=20000).result().get_counts()

    # qiskitはビット列の並びが環境で紛らわしいので、まず生のcountsを出す
    print(counts)

    # 期待：q2 の 0/1 比率は RY(theta)|0> の確率に近い
    # P(0)=cos^2(theta/2), P(1)=sin^2(theta/2)
    p0 = math.cos(theta / 2) ** 2
    p1 = math.sin(theta / 2) ** 2
    print("Expected P(q2=0),P(q2=1) =", p0, p1)


if __name__ == "__main__":
    main()
