from cryptography.hazmat.primitives.asymmetric import x25519

def get_classical_secrets():
    # 1. Generate keys
    alice_private = x25519.X25519PrivateKey.generate()
    bob_private = x25519.X25519PrivateKey.generate()
    
    alice_public = alice_private.public_key()
    bob_public = bob_private.public_key()
    
    # 2. Mix the keys to get the shared secrets
    alice_shared = alice_private.exchange(bob_public)
    bob_shared = bob_private.exchange(alice_public)
    
    # 3. "Return" (hand back) the final secrets to whoever asks for them
    return alice_shared, bob_shared