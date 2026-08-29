# ⚛️ Quantum Physics & IBM Qiskit Quantum Computing

This repository contains a comprehensive guide and hands-on laboratory implementation for quantum computing using IBM Qiskit and OpenQASM. It demonstrates quantum physics fundamentals, resonance simulation, and Grover's algorithm applied to a 4-qubit drug molecular formula search on both local simulators (`AerSimulator`) and real IBM Quantum hardware.

## Table of Contents
- [1. Fundamental Concepts](#1-fundamental-concepts)
  - [1.1 Quantum Physics & Energy Resonance](#11-quantum-physics--energy-resonance)
  - [1.2 Electron Resonance & Ground State Optimization](#12-electron-resonance--ground-state-optimization)
  - [1.3 Why Quantum Computers Are Needed](#13-why-quantum-computers-are-needed)
  - [1.4 Quantum Computers & Business Benefits](#14-quantum-computers--business-benefits)
  - [1.5 IBM Quantum API Access](#15-ibm-quantum-api-access)
  - [1.6 IBM Qiskit Framework](#16-ibm-qiskit-framework)
  - [1.7 AerSimulator: Quantum Simulator](#17-aersimulator-quantum-simulator)
  - [1.8 Qubits & 4-Qubit Code Example](#18-qubits--4-qubit-code-example)
  - [1.9 Drug Formula Case Study (Qubit 2 = 1)](#19-drug-formula-case-study-qubit-2--1)
  - [1.10 Qiskit vs OpenQASM](#110-qiskit-vs-openqasm)
  - [1.11 IBM Quantum Free Execution Quota](#111-ibm-quantum-free-execution-quota)
- [2. System Architecture & Qubit Concepts](#2-system-architecture--qubit-concepts)
  - [2.1 Architecture Diagram Overview](#21-architecture-diagram-overview)
  - [2.2 Qubit Concepts & Quantum Elements](#22-qubit-concepts--quantum-elements)
- [3. Evidence & Step-by-Step Implementation](#3-evidence--step-by-step-implementation)
  - [3.1 Environment & Setup Evidence](#31-environment--setup-evidence)
  - [3.2 Simulation Execution Evidence](#32-simulation-execution-evidence)
  - [3.3 IBM Quantum Platform & QPU Execution Evidence](#33-ibm-quantum-platform--qpu-execution-evidence)

---

## 1. Fundamental Concepts

### 1.1 Quantum Physics & Energy Resonance
Quantum physics is the study of matter and energy at the atomic and subatomic levels. Unlike classical physics, quantum particles exhibit wave-particle duality, superposition, and quantum entanglement.

IBM Quantum hardware uses **superconducting transmon qubits** based on Josephson Junction LC circuits. Energy resonance occurs when microwaves excite quantum energy states (seeking ground states or transitions), allowing precise manipulation of quantum information without relying on free electron spins.

### 1.2 Electron Resonance & Ground State Optimization
Electron resonance occurs when electrons interact and seek their lowest, most comfortable energy state (ground state). In chemical reactions and molecular bonding, electrons naturally rearrange their quantum interaction states to find the optimal, most stable energy configuration. Quantum mechanics models these electron interaction energy landscapes accurately.

### 1.3 Why Quantum Computers Are Needed
Classical supercomputers simulate molecular interactions by calculating electron positions sequentially. However, because electron interaction states grow exponentially ($2^N$ for $N$ electrons), classical computers quickly hit an insurmountable computational wall when simulating even medium-sized molecules (like caffeine or penicillin).

Quantum computers are needed because they process information natively using the exact quantum principles (superposition and entanglement) that govern nature. Instead of guessing billions of combinations one by one, a quantum computer evaluates all electron interaction states simultaneously to find optimal ground-state energy configurations in seconds.

### 1.4 Quantum Computers & Business Benefits
A quantum computer is a computing device that harnesses the laws of quantum mechanics to process information. While classical computers rely on binary bits (`0` or `1`), quantum computers process complex quantum states.

**Key Benefits:**
- **Molecular & Chemical Simulation:** Accelerates drug discovery and material science by simulating complex molecular electronic structures.
- **Optimization:** Solves logistics, financial portfolio balancing, and routing problems exponentially faster.
- **Cryptography & Security:** Enhances encryption models and enables quantum key distribution (QKD).

### 1.5 IBM Quantum API Access
IBM provides cloud-based access to real quantum hardware (QPUs) and high-performance simulators through IBM Quantum Platform.

- **Platform URL:** [https://quantum.ibm.com](https://quantum.ibm.com)
- **API Endpoint / Services:** Integrated via `qiskit-ibm-runtime` to submit jobs directly to IBM Quantum backends.

### 1.6 IBM Qiskit Framework
**Qiskit** is an open-source Python SDK developed by IBM for working with quantum computers at the level of circuits, pulse sequences, and algorithms. It allows developers to create quantum programs in Python and execute them on local simulators or IBM quantum devices.

### 1.7 AerSimulator: Quantum Simulator
`AerSimulator()` is a high-performance quantum simulator included in the `qiskit-aer` package. It mimics real quantum hardware on a classical machine. Using `AerSimulator()` allows developers to build, test, and debug quantum algorithms locally before consuming real quantum execution time on actual QPUs.

### 1.8 Qubits & 4-Qubit Code Example
A **qubit** (quantum bit) is the basic unit of quantum information. A qubit can exist in a state of $|0\rangle$, $|1\rangle$, or a linear superposition of both:

$$|\psi\rangle = \alpha|0\rangle + \beta|1\rangle$$

When working with 4 qubits (representing 4 qubit registers/quantum parameters/electrons), the system can hold $2^4 = 16$ simultaneous state combinations.

```python
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

# Initialize a 4-qubit circuit with 4 classical bit registers
qc = QuantumCircuit(4, 4)

# Apply Hadamard gates to put all 4 qubits into superposition
qc.h([0, 1, 2, 3])

# Measure all qubits
qc.measure([0, 1, 2, 3], [0, 1, 2, 3])

# Execute on AerSimulator
simulator = AerSimulator()
transpiled_qc = transpile(qc, simulator)
result = simulator.run(transpiled_qc, shots=1024).result()
print("Measurement Results:", result.get_counts())
```

### 1.9 Drug Formula Case Study (Qubit 2 = 1)
In drug discovery, 4 qubits can model a chemical compound where the 4th qubit represents a specific active ingredient parameter. To find a valid molecular formula, a binding constraint requires **Qubit 2 to always equal 1**.

Grover's Search Algorithm is utilized to amplify states satisfying $Qubit_2 = 1$:

```python
from qiskit import QuantumCircuit, transpile
from qiskit.circuit.library import GroverOperator
from qiskit_aer import AerSimulator

# 1. Define Oracle for condition: Qubit 2 MUST be 1
oracle = QuantumCircuit(4)
oracle.z(2)  # Phase flip states where Qubit 2 = 1

# 2. Build Grover Operator
grover_op = GroverOperator(oracle)

# 3. Build Main Circuit
qc = QuantumCircuit(4, 4)
qc.h([0, 1, 2, 3])               # Uniform superposition
qc.append(grover_op, [0, 1, 2, 3]) # Amplify valid target states
qc.measure([0, 1, 2, 3], [0, 1, 2, 3])

# 4. Simulate & Filter
simulator = AerSimulator()
transpiled_qc = transpile(qc, simulator)
counts = simulator.run(transpiled_qc, shots=1024).result().get_counts()

# Note: Qiskit binary index is right-to-left (Index 1 is Qubit 2)
target_group = {state: count for state, count in counts.items() if state[1] == '1'}
print("Filtered Target States (Qubit 2 = 1):", target_group)
```

### 1.10 Qiskit vs OpenQASM
- **Qiskit:** A high-level Python software development kit (SDK) used to construct, manipulate, and analyze quantum algorithms programmatically.
- **OpenQASM (Quantum Assembly Language):** An open intermediate representation for quantum instructions (standard extension `.qasm`). It acts like machine-level assembly for quantum computers, allowing circuits to be exported, transferred, and executed across different hardware vendors.

### 1.11 IBM Quantum Free Execution Quota
IBM Quantum provides a **Free Plan** with an allocated **Quantum Processing Unit (QPU) Execution Time of 10 minutes per 28-day period (monthly cycle)**. This quota applies to real quantum hardware jobs, while local simulations using `AerSimulator()` remain completely free and unlimited.

---

## 2. System Architecture & Qubit Concepts

### 2.1 Architecture Diagram Overview
The system architecture illustrates the full workflow from quantum circuit design to execution:

![Architecture Diagram](design/aristektur.png)

```
+-------------------------------------------------------------------+
|                        Python & Qiskit SDK                        |
|   (QuantumCircuit, Hadamard Superposition, Grover Oracle Z Gate)  |
+-------------------------------------------------------------------+
                                  |
                                  v
+-------------------------------------------------------------------+
|                     OpenQASM 3.0 Intermediate                     |
|            (Assembly Gates: h q[i], z q[2], ccx, measure)         |
+-------------------------------------------------------------------+
                                  |
                +-----------------+-----------------+
                |                                   |
                v                                   v
+-------------------------------+   +-------------------------------+
|  Local Simulator Execution    |   |  IBM Quantum Hardware (QPU)   |
|   (qiskit_aer.AerSimulator)   |   |   (Cloud Job & Hardware Exec) |
+-------------------------------+   +-------------------------------+
                |                                   |
                +-----------------+-----------------+
                                  |
                                  v
+-------------------------------------------------------------------+
|                 Measurement & Statistical Analysis                 |
|             (Filtering Target States where Qubit 2 = 1)          |
+-------------------------------------------------------------------+
```

### 2.2 Qubit Concepts & Quantum Elements
- **Superposition State ($H$ Gate):** Prepares all 4 qubits in an equal probability distribution across all $2^4 = 16$ computational basis states.
- **Oracle Phase Gate ($Z$ Gate):** Applies a phase shift to target state configurations meeting the criteria (Qubit 2 = 1).
- **Diffuser Operator:** Amplifies the probability amplitude of target states while suppressing non-target states.
- **Measurement ($M$ Gate):** Collapses quantum wavefunctions into classical bit values (`0` or `1`) stored in 4 classical registers (`c[0..3]`).

---

## 3. Evidence & Step-by-Step Implementation

This section details all execution evidence artifacts located in the `ss/` folder.

### 3.1 Environment & Setup Evidence

#### 1. Python in Virtual Environment
![1-python-in-venv.png](ss/1-python-in-venv.png)
- **Description:** Verifies that Python is executing within an isolated virtual environment (`.venv`). This ensures package independence and clean dependency management for quantum development.

#### 2. Requirements File Configuration
![2-python-requriment-qiskit.png](ss/2-python-requriment-qiskit.png)
- **Description:** Displays the project `requirements.txt` file listing required quantum dependencies, including `qiskit`, `qiskit-aer`, and `matplotlib` for circuit visualizations.

#### 3. Package Installation Logs
![3-python-install-requirment-qiskit.png](ss/3-python-install-requirment-qiskit.png)
- **Description:** Displays terminal output from `pip install -r requirements.txt`. Confirms successful compilation and installation of Qiskit SDK modules.

---

### 3.2 Simulation Execution Evidence

#### 4. Python Qiskit Simulation Output
![4-python-qiskit-simulation-resultt.png](ss/4-python-qiskit-simulation-resultt.png)
- **Description:** Shows the execution of `main.py` using `AerSimulator()`. It displays the census distribution across 1024 shots, successfully filtering states where Qubit 2 equals 1 and identifying the highest frequency target bitstring.

---

### 3.3 IBM Quantum Platform & QPU Execution Evidence

#### 6. IBM Quantum Account Registration
![6-ibm-quantum-computer-registier.png](ss/6-ibm-quantum-computer-registier.png)
- **Description:** Captures the sign-up and authentication process on IBM Quantum Platform ([https://quantum.ibm.com](https://quantum.ibm.com)), creating user credentials to access real quantum hardware.

#### 7. IBM Quantum Dashboard Overview
![7-ibm-quantum-computer-platform-dashboard.png](ss/7-ibm-quantum-computer-platform-dashboard.png)
- **Description:** Displays the main IBM Quantum Cloud Dashboard. Shows active API tokens, available QPU systems, pending jobs, and the 10-minute free execution time quota per 28-day monthly cycle.

#### 9. IBM Quantum Backend Instance Details
![9-ibm-quantum-computer-detail-instance.png](ss/9-ibm-quantum-computer-detail-instance.png)
- **Description:** Details specific real quantum processor instances (such as IBM Eagle / Heron processors), displaying operational parameters like qubit count, error rates, and queue status.

#### 10. Qiskit Code Conversion to OpenQASM
![10-ibm-quantum-computer-convert-qiskit-to-openqsam.png](ss/10-ibm-quantum-computer-convert-qiskit-to-openqsam.png)
- **Description:** Illustrates translating Python Qiskit circuits (`main.py`) into standardized OpenQASM 3.0 format (`main.qasm`) for cross-platform hardware compatibility.

#### 11. Submitting OpenQASM Circuit
![11-ibm-quantum-computer-convert-qiskit-to-openqsam-run-circuit.png](ss/11-ibm-quantum-computer-convert-qiskit-to-openqsam-run-circuit.png)
- **Description:** Shows the submission interface on IBM Quantum Composer where OpenQASM 3.0 code is loaded and prepared for execution on IBM backends.

#### 12. Hardware Job Processing Stage 1
![12-ibm-quantum-computer-convert-qiskit-to-openqsam-run-circuit-in-proses.png](ss/12-ibm-quantum-circuit-convert-qiskit-to-openqsam-run-circuit-in-proses.png)
- **Description:** Displays the initial job queue state after submitting the circuit to an IBM Quantum hardware backend.

#### 13. Hardware Job Processing Stage 2
![13-ibm-quantum-computer-convert-qiskit-to-openqsam-run-circuit-in-proses-2.png](ss/13-ibm-quantum-computer-convert-qiskit-to-openqsam-run-circuit-in-proses-2.png)
- **Description:** Tracks active hardware execution progress as the quantum processor executes gate sequences and performs measurements.

#### 14. QPU Execution Result & Census Histogram
![14-ibm-quantum-computer-convert-qiskit-to-openqsam-run-circuit-in-result-sensus-mesuaring.png](ss/14-ibm-quantum-computer-convert-qiskit-to-openqsam-run-circuit-in-result-sensus-mesuaring.png)
- **Description:** Displays final measurement census results directly from IBM Quantum hardware. Shows count distributions and probability charts for measured qubit states.

#### 15. Alternative API Token Configuration
![15-ibm-quantum-computer-create-api-alternatif.png](ss/15-ibm-quantum-computer-create-api-alternatif.png)
- **Description:** Demonstrates creating and managing API tokens in IBM Quantum settings to authenticate programmatically via Python scripts.