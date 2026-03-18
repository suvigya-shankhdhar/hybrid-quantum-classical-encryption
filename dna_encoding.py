def master_seed_to_dna(master_seed_bytes):
    """
    Takes the raw bytes of the Master Seed and converts it into a synthetic DNA sequence.
    """
    # 1. Convert the raw bytes into a long string of 0s and 1s
    # '08b' ensures every single byte is perfectly represented as 8 bits.
    binary_string = ''.join(format(byte, '08b') for byte in master_seed_bytes)
    
    # 2. Define the Biological Translation Rules
    dna_rules = {
        '00': 'A',
        '01': 'C',
        '10': 'G',
        '11': 'T'
    }
    
    dna_sequence = ""
    
    # 3. Read the binary string two numbers at a time and translate
    for i in range(0, len(binary_string), 2):
        bit_pair = binary_string[i:i+2]
        dna_sequence += dna_rules[bit_pair]
        
    return binary_string, dna_sequence