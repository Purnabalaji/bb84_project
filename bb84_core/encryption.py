def xor_encrypt(message: str, key: str) -> str:
    """Encrypts a binary string message using XOR with the key."""
    return ''.join(str(int(m)^int(k)) for m, k in zip(message, key))

def message_to_binary(message: str) -> str:
    """Convert ASCII message to binary string."""
    return ''.join(format(ord(c), '08b') for c in message)
