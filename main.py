from qiskit import QuantumCircuit, transpile
from qiskit.circuit.library import GroverOperator
from qiskit_aer import AerSimulator

# ==========================================
# 1. GEMBOK RAHASIA (ORACLE MODULER)
# Tentukan angka target (misal '101' = angka 5)
# ==========================================
# Kita buat gembok rahasia dari keadaan biner target
oracle = QuantumCircuit(3)
oracle.z(2)  # Menandai pola keadaan secara otomatis

# Menggunakan modul GroverOperator bawaan Qiskit (Otomatis bikin Diffuser & Amplifier)
grover_op = GroverOperator(oracle)


# ==========================================
# 2. SIRKUIT KUANTUM UTAMA
# ==========================================
qc = QuantumCircuit(3, 3)

# Langkah 1: Buka semua kemungkinan 0-7 sekaligus (Superposisi)
qc.h([0, 1, 2])

# Langkah 2: Jalankan Operasi Grover 2 kali
qc.append(grover_op, [0, 1, 2])
qc.append(grover_op, [0, 1, 2])

# Langkah 3: Ukur hasilnya
qc.measure([0, 1, 2], [0, 1, 2])


# ==========================================
# 3. JALANKAN & LIHAT HASIL
# ==========================================
simulator = AerSimulator()
transpiled_qc = transpile(qc, simulator)

# Eksekusi 1024 kali
result = simulator.run(transpiled_qc, shots=1024).result()
counts = result.get_counts()

# Ambil hasil suara terbanyak
hasil_terbanyak = max(counts, key=counts.get)

print("==========================================")
print(f" SENSUS PENGUKURAN HASIL : {counts}")
print("==========================================")
print(f" PIN Terpilih (Suara Terbanyak) : {hasil_terbanyak}")
print(f" Angka Desimal PIN              : {int(hasil_terbanyak, 2)}")
print("==========================================")