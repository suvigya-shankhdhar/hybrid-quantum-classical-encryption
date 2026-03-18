from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

# Here is where we import your two previous files!
import key_exchange
import quantum_exchange
import dna_encoding

print("=== INITIATING HYBRID QUANTUM ENVELOPE ===")

# 1. Ask the classical file for its secrets
print("1. Fetching Classical Secrets...")
alice_classic, bob_classic = key_exchange.get_classical_secrets()

# 2. Ask the quantum file for its secrets
print("2. Fetching Quantum Secrets...")
alice_quantum, bob_quantum = quantum_exchange.get_quantum_secrets()

# 3. Fuse them together!
print("3. Fusing Secrets together...")
alice_combined = alice_classic + alice_quantum
bob_combined = bob_classic + bob_quantum

# 4. Mash them into the final 256-bit Master Seed
print("4. Deriving the 256-bit Master Seed...")
kdf = HKDF(
    algorithm=hashes.SHA256(),
    length=32, 
    salt=None,
    info=b'hybrid-kem-handshake',
)

master_seed = kdf.derive(alice_combined)

print("==================================================")
print(f"FINAL MASTER SEED: {master_seed.hex()}")
print("==================================================")
print("5. Translating Master Seed to DNA Sequence...")
dna_result = dna_encoding.master_seed_to_dna(master_seed)

print("==================================================")
print(f"FINAL DNA SEQUENCE: {dna_result}")
print("==================================================")