import oqs
from Crypto.Protocol.KDF import HKDF
from Crypto.Hash import SHA256
from Crypto.PublicKey import ECC
import binascii

# 1. Initialize the Quantum Algorithm (Kyber-768 / ML-KEM)
kem_alg = "Kyber768"
with oqs.KeyEncapsulation(kem_alg) as client:
    # --- RECEIVER SIDE (BOB) ---
    # Bob generates his Quantum Public Key
    public_key_quantum = client.generate_keypair()
    
    # --- SENDER SIDE (ALICE) ---
    # Alice uses Bob's public key to create a "Shared Secret"
    ciphertext, shared_secret_quantum = client.encap_secret(public_key_quantum)
    
    # --- RECEIVER SIDE (BOB) ---
    # Bob decapsulates the ciphertext to get the same Secret
    shared_secret_quantum_bob = client.decap_secret(ciphertext)

# 2. Classical Component (X25519) 
# Simplified for this example: In real life, you'd do a similar exchange.
# Let's assume we generated a 32-byte classical secret.
shared_secret_classical = b'this_is_a_32_byte_classic_secret' 

# 3. The Fusion (Key Derivation Function - KDF)
# We mix the Quantum secret and Classical secret into one 256-bit Master Seed
master_seed = HKDF(shared_secret_quantum + shared_secret_classical, 32, None, SHA256)

print(f"Master Seed (Hex): {binascii.hexlify(master_seed).decode()}")