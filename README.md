# ⚛️ Quatuum Qiskit — Sirkuit Kuantum Kustom (GHZ-3, 10 Qubit)

Proyek ini merancang, menganalisis, dan mensimulasikan sirkuit kuantum kustom menggunakan **Qiskit** dan **Qiskit Aer**.

## 📋 Spesifikasi Sirkuit

| Parameter | Nilai |
|-----------|-------|
| Jumlah qubit | 10 |
| Gate | `H(q0)`, `CNOT(q0→q1)`, `CNOT(q0→q2)` |
| Simulator | Qiskit Aer (ideal, tanpa noise) |
| Shots | 2048 |

---

## 🧠 1. Analisis Teoretis

### State Awal
Semua 10 qubit dimulai pada `|0⟩`:

```
|ψ₀⟩ = |0000000000⟩
```

### Setelah Gerbang Hadamard pada q0
Gerbang Hadamard menciptakan superposisi:

```
H|0⟩ = (1/√2)(|0⟩ + |1⟩)

|ψ₁⟩ = (1/√2)(|0⟩ + |1⟩) ⊗ |0⟩⁹
```

### Setelah CNOT(q0→q1)
CNOT mengentangle q1 mengikuti state q0. Jika q0 = |1⟩, q1 dibalik:

```
|ψ₂⟩ = (1/√2)(|000⟩ + |110⟩) ⊗ |0⟩⁷
```

### Setelah CNOT(q0→q2)
CNOT kedua memperluas entanglement ke q2 — sekarang tiga qubit (0,1,2)
terjerat sempurna membentuk **GHZ-3 (Greenberger–Horne–Zeilinger)**:

```
|ψ₃⟩ = (1/√2)(|000⟩ + |111⟩) ⊗ |0⟩⁷
```

### State Akhir
```
|ψ_final⟩ = (1/√2)(|0000000000⟩ + |1110000000⟩)
```

### Tabel Probabilitas (ideal)

| Basis State (fisika) | Probabilitas | Ekspektasi Shots (2048) |
|----------------------|--------------|--------------------------|
| `0000000000` | 1/2 = 50% | 1024 |
| `1110000000` | 1/2 = 50% | 1024 |
| lainnya | 0 | 0 |

> **Catatan urutan bit Qiskit:** Qiskit menampilkan bitstring paling signifikan di kiri
> (qubit indeks terbesar di paling kiri). Jadi dalam histogram, kedua hasil akan tampil
> sebagai `0000000000` dan `0000000111` (nilai desimal 7), bukan `1110000000`.

---

## 🔬 2. Simulasi Nyata

Jalankan simulasi lokal (AerSimulator, 2048 shots):

```bash
python quantum_circuit.py
```

### Contoh Output yang Diharapkan

Karena simulator ideal, hasil akan sangat dekat dengan 50/50, dengan sedikit
fluktuasi sampling karena jumlah shot terbatas:

```
======================================================================
 SIRKUIT KUANTUM KUSTOM - 10 QUBIT / GHZ-3 STATE
======================================================================
        ┌───┐   ░                              ┌─┐
   q_0: ┤ H ├─■─■─░───────────────────────────┤M├──────
        └───┘ │ │ ░ ┌─┐                       └╥┘┌─┐
   q_1: ──────■─┼─░─┤M├────────────────────────╫─┤M├───
              │ │ ░ └╥┘┌─┐                    ║ └╥┘┌─┐
   q_2: ────────■─░──╫─┤M├─────────────────────╫──╫─┤M├─
              · · ·  ·  ·  ·                   ·  ·  ·
 c_0: ═══════════════╩═════════════════════════╩══╩═════
 ...

----------------------------------------------------------------------
 Jumlah Qubit   : 10
 Jumlah Shot    : 2048
 Simulator      : AerSimulator (ideal)
 Gate           : H(q0), CNOT(q0->q1), CNOT(q0->q2)
----------------------------------------------------------------------

 Hasil Pengukuran (Counts):
 Bitstring      Jumlah   Probabilitas
 ------------   ------   -----------
 0000000000     1031     50.3%
 0000000111     1017     49.7%

 Total shots     : 2048
 Keterangan      : Qubit 0-2 membentuk GHZ-3
                   (|000> + |111>)/sqrt(2)
                   Qubit 3-9 selalu |0>

 Histogram tersimpan : output/histogram_ghz3.png
 QASM tersimpan     : output/circuit.qasm
======================================================================
```

> Angka sebenarnya akan sedikit berbeda di tiap run (± beberapa shot),
> namun selalu mendekati 1024/1024.

---

## 🐳 3. Menjalankan dengan Docker

### Persiapan
Pastikan Docker Desktop sudah berjalan.

### Jalankan simulasi sekali (satu shot run)
```bash
docker compose up --build quantum-sim
```

### Jalankan JupyterLab interaktif
```bash
docker compose up --build jupyter
```
Lalu buka di browser: **http://localhost:8888** — token: `quantum`

Buka notebook `quantum_circuit.ipynb` dan jalankan semua sel.

### Menghentikan semua container
```bash
docker compose down
```

---

## 📁 Struktur Proyek

```
├── quantum_circuit.py    # Skrip simulasi utama (siap dijalankan)
├── quantum_circuit.ipynb # Notebook Jupyter interaktif
├── requirements.txt      # Dependensi Python
├── Dockerfile            # Image Python + Qiskit + Jupyter
├── docker-compose.yml    # Orchestrasi (simulasi + JupyterLab)
├── .gitignore
└── README.md             # Dokumentasi ini
```

---

## 🚀 Menjalankan Lokal (tanpa Docker)

```bash
# 1. Buat virtual environment
python -m venv .venv

# 2. Aktifkan (Windows PowerShell)
.venv\Scripts\Activate.ps1

# 3. Install dependensi
pip install -r requirements.txt

# 4. Jalankan simulasi
python quantum_circuit.py

# 5. (Opsional) Jalankan JupyterLab
jupyter lab
```

---

## 📊 Interpretasi Fisika

Sirkuit ini menghasilkan **state GHZ-3**: tiga qubit (0,1,2) terjerat
sempurna, sementara qubit 3–9 tetap berada pada `|0⟩`. Ketika diukur,
ketiga qubit selalu muncul **identik** — semuanya `0` atau semuanya `1` —
dengan probabilitas masing-masing 50%. Ini adalah contoh klasik korelasi
non-lokal dalam mekanika kuantum.