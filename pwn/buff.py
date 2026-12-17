from pwn import *
p = remote("chal.tuctf.com", 30007, timeout=10)
p.recvuntil(b"> ")
p.sendline(b"AAAAAAAAAAAAAAAAAAAA")   # Q1 long
print("Q1:", p.recvline())
p.recvuntil(b"> ")
p.sendline(b"B")                     # Q2 court
print("Q2:", p.recvline())           # "B" ? "BAAAAAAAA..." ? "BAAAA" ?
p.recvuntil(b"> ")
p.send(b"\n")                        # Q3 vide
print("Q3:", p.recvline())           # "BAAA..." conservé ?
p.close()
