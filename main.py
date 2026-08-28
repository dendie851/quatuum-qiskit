from qiskit import QuantumCircuit, transpile
from qiskit.circuit.library import GroverOperator
from qiskit_aer import AerSimulator

# ==========================================
# 1. ORACLE GROUP (QUBIT 2 = 1)
# ==========================================
oracle = QuantumCircuit(4)
oracle.z(2)  # Menandai seluruh kelompok state yang Qubit 2-nya bernilai 1

grover_op = GroverOperator(oracle)

# ==========================================
# 2. SIRKUIT UTAMA
# ==========================================
qc = QuantumCircuit(4, 4)
qc.h([0, 1, 2, 3])  # Superposisi awal

# Memasukkan Group Grover Operator
qc.append(grover_op, [0, 1, 2, 3])

qc.measure([0, 1, 2, 3], [0, 1, 2, 3])

# ==========================================
# 3. EKSEKUSI DAN ANALISIS SENSUS
# ==========================================
simulator = AerSimulator()
transpiled_qc = transpile(qc, simulator)
result = simulator.run(transpiled_qc, shots=1024).result()
counts = result.get_counts()

# Saring hanya kelompok state yang memenuhi syarat Qubit 2 = 1
# Qiskit membaca string biner dari kanan ke kiri: index [1] adalah Qubit 2
kelompok_target = {state: shot for state, shot in counts.items() if state[1] == '1'}

# Cari hasil dengan sensus terbesar di dalam kelompok target tersebut
terbesar_di_kelompok = max(kelompok_target, key=kelompok_target.get)
total_shots_kelompok = sum(kelompok_target.values())

# ==========================================
# 4. HASIL AKHIR
# ==========================================
print("==========================================")
print(f" SENSUS HASIL MEASUREMENT  : {counts}")
print("==========================================")
print(f" Total Sensus Kelompok (Qubit 2 = 1) : {total_shots_kelompok} / 1024 Shots")
print(f" Kode Biner Terbesar di Kelompok    : {terbesar_di_kelompok}")
print(f" Jumlah Sensus Terbesar             : {kelompok_target[terbesar_di_kelompok]} Shots")
print("==========================================")