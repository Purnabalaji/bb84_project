import socket
from bb84_core.keygeneration import generate_bb84_key
from bb84_core.encryption import xor_encrypt, message_to_binary

SERVER_IP = '127.0.0.1'  # Change to server's public IP when testing over internet
PORT = 5000

message = "Hello from Device A!"
binary_msg = message_to_binary(message)
print(f"[*] Original Message: {message}")
print(f"[*] Binary Message: {binary_msg}")

# Generate BB84 key
key = generate_bb84_key(len(binary_msg), eavesdropper_present=False)

# Encrypt
ciphertext = xor_encrypt(binary_msg, key)
print(f"[+] Ciphertext: {ciphertext}")

# Send ciphertext to server
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((SERVER_IP, PORT))
client.send(ciphertext.encode())
print("[+] Message sent successfully.")

client.close()
