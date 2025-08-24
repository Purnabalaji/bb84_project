def xor_decrypt(ciphertext: str, key: str) -> str:
    """Decrypts a binary string ciphertext using XOR with the key."""
    binary_message = ''.join(str(int(c)^int(k)) for c, k in zip(ciphertext, key))
    return binary_to_message(binary_message)

def binary_to_message(binary_str: str) -> str:
    """Convert binary string to ASCII message."""
    chars = [chr(int(binary_str[i:i+8], 2)) for i in range(0, len(binary_str), 8)]
    return ''.join(chars)
