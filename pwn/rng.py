
from pwn import *
from concurrent.futures import ThreadPoolExecutor
import re

HOST, PORT = "chal.tuctf.com", 30007

def probe(_):
    p = remote(HOST, PORT, level="error", timeout=5)
    p.recvuntil(b"> ")
    bits = ""

    for i in range(21):
        p.sendline(b"test")
        line = p.recvline(timeout=5).decode(errors="replace")
        m = re.search(r"is (Yes|No)", line)
        bits += "1" if m and m.group(1) == "Yes" else "0"

        if i < 20:
            p.recvuntil(b"> ")

    p.close()
    return bits

with ThreadPoolExecutor(max_workers=5) as pool:
    for i, sequence in enumerate(pool.map(probe, range(5)), 1):
        print(f"Connexion {i}: {sequence}")
