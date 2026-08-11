import math
import time
import numpy as np
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

# ==========================================
# 1. PREPARASI HASH & PARAMETER PIN (14 QUBIT)
# ==========================================
# 14 Qubit = 2^14 = 16.384 kombinasi (Sangat cukup untuk PIN 4-digit: 0000 - 9999)
N_QUBITS = 14
TARGET_PIN_DEC = 7482  # PIN 4-digit yang ingin dicari

# Format PIN ke string biner sepanjang 14-bit
TARGET_PIN_BIN = format(TARGET_PIN_DEC, f'0{N_QUBITS}b')

# Contoh Rumus Toy-Hash: (x + 300) mod 16384
HASH_OFFSET = 300
TARGET_HASH_DEC = (TARGET_PIN_DEC + HASH_OFFSET) % (2**N_QUBITS)
TARGET_HASH_BIN = format(TARGET_HASH_DEC, f'0{N_QUBITS}b')

print("==================================================")
print(f" DEMO PERETASAN PIN METODE HASH ({N_QUBITS}-QUBIT)")
print("==================================================")
print(f"Target Hash Diketahui (Desimal) : {TARGET_HASH_DEC}")
print(f"Target Hash Diketahui (Biner)   : {TARGET_HASH_BIN}")
print(f"Mencari Nilai Input PIN Asli...")
print("==================================================\n")

# ==========================================
# 2. KONSTRUKSI SIRKUIT DINAMIS
# ==========================================

def build_hash_oracle(n_qubits, target_bin):
    """Oracle Dinamis untuk Menandai State Biner Target"""
    qc = QuantumCircuit(n_qubits, name="Hash_Oracle")
    
    # Reversi bit untuk penyesuaian endianness Qiskit
    reversed_target = target_bin[::-1]
    
    # Flip bit '0' menjadi '1'
    for i, bit in enumerate(reversed_target):
        if bit == '0':
            qc.x(i)
            
    # Multi-controlled Phase Flip (Multi-Controlled Z)
    qc.h(n_qubits - 1)
    qc.mcx(list(range(n_qubits - 1)), n_qubits - 1)
    qc.h(n_qubits - 1)
    
    # Kembalikan kondisi bit
    for i, bit in enumerate(reversed_target):
        if bit == '0':
            qc.x(i)
            
    return qc.to_gate()

def build_diffuser(n_qubits):
    """Operator Diffuser Dinamis"""
    qc = QuantumCircuit(n_qubits, name="Diffuser")
    qc.h(range(n_qubits))
    qc.x(range(n_qubits))
    
    qc.h(n_qubits - 1)
    qc.mcx(list(range(n_qubits - 1)), n_qubits - 1)
    qc.h(n_qubits - 1)
    
    qc.x(range(n_qubits))
    qc.h(range(n_qubits))
    return qc.to_gate()


# ==========================================
# 3. PERAKITAN SIRKUIT GROVER
# ==========================================
qc_grover = QuantumCircuit(N_QUBITS, N_QUBITS)

# Step A: Inisialisasi Superposisi
qc_grover.h(range(N_QUBITS))

# Step B: Hitung Jumlah Iterasi Grover Optimal: ≈ (pi / 4) * sqrt(2^N)
total_states = 2**N_QUBITS
iterations = math.floor((math.pi / 4) * math.sqrt(total_states))

print(f"Ruang Pencarian Total : {total_states:,} kemungkinan state")
print(f"Iterasi Grover Optimal : {iterations} kali iterasi kuantum\n")

# Panggil Oracle dan Diffuser sesuai jumlah iterasi
oracle_gate = build_hash_oracle(N_QUBITS, TARGET_PIN_BIN)
diffuser_gate = build_diffuser(N_QUBITS)

start_time = time.time()
for _ in range(iterations):
    qc_grover.append(oracle_gate, range(N_QUBITS))
    qc_grover.append(diffuser_gate, range(N_QUBITS))

# Step C: Pengukuran
qc_grover.measure(range(N_QUBITS), range(N_QUBITS))


# ==========================================
# 4. SIMULASI & EKSEKUSI
# ==========================================
simulator = AerSimulator()

# Transpile sirkuit kustom menjadi gerbang dasar
transpiled_circuit = transpile(qc_grover, simulator)

# Eksekusi sirkuit
shots = 1024
result = simulator.run(transpiled_circuit, shots=shots).result()
execution_time = time.time() - start_time
counts = result.get_counts()

# Cari hasil dengan frekuensi terbanyak
found_bin = max(counts, key=counts.get)
found_dec = int(found_bin, 2)
found_shots = counts[found_bin]
accuracy = (found_shots / shots) * 100

print("--- HASIL PENGUKURAN KUANTUM ---")
print(f"Waktu Eksekusi Simulasi : {execution_time:.4f} detik")
print(f"Kombinasi Biner Terpilih : {found_bin}")
print(f"PIN Input Terdeteksi     : {found_dec}")
print(f"Tingkat Akurasi          : {accuracy:.2f}% ({found_shots}/{shots} shots)")

# Verifikasi Hasil secara Klasik
calculated_hash = (found_dec + HASH_OFFSET) % total_states
if calculated_hash == TARGET_HASH_DEC:
    print("\n[BERHASIL] Komputer kuantum menemukan PIN asli yang cocok!")
    print(f"Bukti Verifikasi: ({found_dec} + {HASH_OFFSET}) mod {total_states} = {calculated_hash} (Sesuai dengan Hash Target)")
else:
    print("\n[GAGAL] Hasil tidak cocok.")