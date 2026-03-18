# Hybrid Post-Quantum Key Encapsulation (KEM)
This project implements a Hybrid Key Encapsulation Mechanism (KEM) designed to be resilient against both classical and quantum-computing attacks. It fuses classical elliptic curve cryptography with post-quantum algorithms.

## Features
* Quantum-Resistant: Utilizes Kyber-768 (ML-KEM), a NIST-standardized lattice-based algorithm.
* Classical Reliability: Layered with X25519 (Curve25519) for proven classical security.
* Hybrid Fusion: Uses a SHA-256 based HKDF (Key Derivation Function) to combine secrets, ensuring security as long as at least one primitive remains unbroken.

## Project Structure
* main_hybrid.py: The central orchestrator that runs the full handshake and fusion.
* quantum_exchange.py: Handles the Kyber-768 key generation and encapsulation.
* key_exchange.py: Manages the classical X25519 key exchange.
* dna_encoding.py: Logic for converting binary master seeds into synthetic DNA strings.
* phase1_kem.py: Initial implementation and research notes on KEM integration.
