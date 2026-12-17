from pwn import *
p = remote("chal.tuctf.com", 30007)
p.recvuntil(b"> ")
for q in [b"Is it 5?", b"Is it 5?", b"Is it greater than 10?", b"Is it a prime?"]:
    p.sendline(q)
    print(p.recvline())
    p.recvuntil(b"> ")
