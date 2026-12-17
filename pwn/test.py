
from pwn import *
import re

HOST = "chal.tuctf.com"
PORT = 30007

p = remote(HOST, PORT)
p.recvuntil(b"Question 1/21 > ")

bits = ""

# 20 questions binaires, puis une réponse finale
for i in range(20):
    p.sendline(b"test")

    line = p.recvline(timeout=5).decode(errors="replace")
    match = re.search(r'is (Yes|No)', line)

    if not match:
        print("Réponse inattendue :", repr(line))
        break

    bit = "1" if match.group(1) == "Yes" else "0"
    bits += bit
    print(f"Question {i+1:02}: {bit}")

    if i < 19:
        p.recvuntil(f"Question {i+2}/21 > ".encode())

print("\nBits :", bits)

if len(bits) == 20:
    number = int(bits, 2)

    print("Décimal :", number)
    print("Hexadécimal :", hex(number))
    print("Bytes :", number.to_bytes(3, "big"))

    # Lire le prompt final
    prompt = p.recvuntil(b"> ", timeout=5)
    print("Prompt final :", repr(prompt))

    p.sendline(bits.encode())
    print(p.recvall(timeout=3).decode(errors="replace"))

p.close()
