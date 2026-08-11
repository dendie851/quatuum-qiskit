FROM python:3.11-slim

RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

RUN pip install --no-cache-dir qiskit>=1.0.0 qiskit-aer>=0.13.0 matplotlib>=3.7.0

# Perubahan di baris ini agar container tetap hidup di background
CMD ["tail", "-f", "/dev/null"]