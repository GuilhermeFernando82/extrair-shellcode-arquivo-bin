# xor_encrypt.py

# Substitua 'payload.bin' pelo nome do seu arquivo
PAYLOAD_FILE = 'shellcode.bin' 
# Sua chave XOR (deve ser um valor entre 0 e 255)
XOR_KEY = 0x41 

# Leitura do payload binário
with open(PAYLOAD_FILE, 'rb') as f:
    shellcode_bytes = f.read()

# Criptografia XOR
encrypted_bytes = bytearray()
for byte in shellcode_bytes:
    encrypted_bytes.append(byte ^ XOR_KEY)

# Salvar o array criptografado no formato C# para fácil cópia
output = "byte[] encrypted_buf = new byte[] {\n    "
output += ", ".join(f"0x{b:x}" for b in encrypted_bytes)
output += "\n};"

with open('encrypted_shellcode.txt', 'w') as f:
    f.write(output)

print(f"Shellcode criptografado salvo em 'encrypted_shellcode.txt' com a chave 0x{XOR_KEY:x}.")