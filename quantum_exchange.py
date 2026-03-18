from kyber_py.ml_kem import ML_KEM_768

def get_quantum_secrets():
    # 1. Generate keys
    ek, dk = ML_KEM_768.keygen()
    
    # 2. Lock the secret and share it
    alice_shared, ciphertext = ML_KEM_768.encaps(ek)
    bob_shared = ML_KEM_768.decaps(dk, ciphertext)
    
    # 3. "Return" the final quantum secrets
    return alice_shared, bob_shared