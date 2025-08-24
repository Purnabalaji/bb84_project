from bb84_core.keygeneration import generate_bb84_key
from bb84_core.encryption import xor_encrypt, message_to_binary
from bb84_core.decryption import xor_decrypt

# Input message
message = "Top Secret Mission at 0400 Hrs"

# Convert to binary
binary_msg = message_to_binary(message)
print("[*] Original message:", message)
print("[*] Binary message:", binary_msg)

# Generate BB84 key
key = generate_bb84_key(len(binary_msg), eavesdropper_present=False)
print("[+] Shared key generated:", key)

# Encrypt
ciphertext = xor_encrypt(binary_msg, key)
print("[+] Ciphertext (binary):", ciphertext)

# Decrypt
decrypted_msg = xor_decrypt(ciphertext, key)
print("[+] Decrypted message:", decrypted_msg)
