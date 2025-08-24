import socket
from bb84_core.keygeneration import generate_bb84_key
from bb84_core.decryption import xor_decrypt

HOST = '0.0.0.0'
PORT = 5000

# Create socket
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(1)

print(f"[*] Listening on {HOST}:{PORT}")

conn, addr = server.accept()
print(f"[+] Connection from {addr}")

# Receive ciphertext length & ciphertext
ciphertext = conn.recv(4096).decode()
print(f"[*] Received ciphertext: {ciphertext}")

# Generate BB84 key (same length as ciphertext)
key = generate_bb84_key(len(ciphertext), eavesdropper_present=False)

# Decrypt
message = xor_decrypt(ciphertext, key)
print(f"[+] Decrypted message: {message}")

conn.close()
server.close()
