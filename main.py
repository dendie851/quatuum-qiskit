import matplotlib.pyplot as plt
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

# ==========================================
# 1. SISTEM GEMBOK RAHASIA (BLACK BOX)
# Ini adalah sistem luar/gembok yang dipasang.
# Komputer kuantum tidak membaca nilai angka di sini.
# ==========================================
def gembok_rahasia(circuit):
    """
    Oracle: Memberi pembalikan fasa (sinyal) pada kombinasi 
    kunci yang cocok tanpa membocorkan angkanya secara langsung.
    """
    circuit.x(1)                                    # Transformasi bit kunci
    circuit.h(2); circuit.mcx([0, 1], 2); circuit.h(2) # Phase Flip
    circuit.x(1)                                    # Kembalikan kondisi bit

def diffuser(circuit):
    """
    Amplifier: Memperbesar amplitudo gelombang yang diberi sinyal oleh gembok.
    """
    circuit.h([0, 1, 2]); circuit.x([0, 1, 2])
    circuit.h(2); circuit.mcx([0, 1], 2); circuit.h(2)
    circuit.x([0, 1, 2]); circuit.h([0, 1, 2])


# ==========================================
# 2. PROSES PEMROGRAMAN KOMPUTER KUANTUM
# (Komputer kuantum hanya berhubungan dengan fungsi gembok)
# ==========================================
N_QUBITS = 3
qc = QuantumCircuit(N_QUBITS, N_QUBITS)

print("==========================================")
print("  PROSES PENCARIAN PIN KOMPUTER KUANTUM   ")
print("==========================================")
print("1. Membuka seluruh kemungkinan (Superposisi 000 - 111)...")
# STEP A: Superposisi Awal (Buka semua kemungkinan sekaligus)
qc.h([0, 1, 2])

print("2. Mengirim gelombang kuantum ke gembok & memutar amplitudo (2 Iterasi)...")
# STEP B: Terapkan Algoritma Grover (2 Iterasi)
for _ in range(2):
    gembok_rahasia(qc)  # Komputer kuantum hanya memanggil gembok
    diffuser(qc)        # Komputer kuantum memperbesar sinyalnya

# STEP C: Ukur Hasil Keadaan Kuantum
qc.measure([0, 1, 2], [0, 1, 2])


# ==========================================
# 3. SIMULASI EKSEKUSI & SENSUS PENGUKURAN
# ==========================================
simulator = AerSimulator()
transpiled_qc = transpile(qc, simulator)

# Eksekusi sirkuit sebanyak 1024 kali pengujian (shots)
shots = 1024
result = simulator.run(transpiled_qc, shots=shots).result()
counts = result.get_counts()

# ==========================================
# 4. KESIMPULAN (DILIHAT DARI SENSUS TERBANYAK)
# ==========================================
# Mengambil kunci dengan hasil suara terbanyak
hasil_terbanyak = max(counts, key=counts.get)
jumlah_suara = counts[hasil_terbanyak]
persentase = (jumlah_suara / shots) * 100

print("\n--- HASIL SENSUS PENGUKURAN (1024 SHOTS) ---")
print(f"Distribusi Pengukuran : {counts}")
print("------------------------------------------")
print(f"Kombinasi Biner Terpilih (Suara Terbanyak) : {hasil_terbanyak}")
print(f"Hasil Konversi ke Desimal                  : {int(hasil_terbanyak, 2)}")
print(f"Tingkat Keyakinan Kuantum                  : {persentase:.1f}% ({jumlah_suara}/{shots} kali)")
print("==========================================")