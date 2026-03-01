from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator


def main():
    # Bell state: (|00> + |11>)/sqrt(2)
    qc = QuantumCircuit(2, 2)
    qc.h(0)  # superposition on qubit 0
    qc.cx(0, 1)  # entangle qubit 0 -> qubit 1
    qc.measure([0, 1], [0, 1])

    # qc.draw("mpl", filename="quantum_circuit.png")
    print(qc.draw())

    backend = AerSimulator()
    tqc = transpile(qc, backend)

    job = backend.run(tqc, shots=10000)
    result = job.result()
    counts = result.get_counts()

    print(counts)


if __name__ == "__main__":
    main()
