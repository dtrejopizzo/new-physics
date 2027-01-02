from math import comb
def local(s):
    return all(((s>>(2*j))&3) in (1,2) for j in range(6))
def hop(s):
    if s & 64 and bool(s&4)!=bool(s&16):
        return s^20
    return s
def raise_all(s):
    for j in range(6):
        k=2*j
        if (s>>k)&3 != 2:
            return None
        s ^= 3<<k
    return s
states=range(4096)
lower=sum(1<<(2*j) for j in range(6))
upper=lower<<1
for s in states:
    assert hop(hop(s))==s and bin(s).count("1")==bin(hop(s)).count("1")
    assert not local(s) or bin(s).count("1")==6
    assert raise_all(s)==(lower if s==upper else None)
    assert raise_all(hop(s))==raise_all(s)
assert hop(lower)==lower and hop(upper)==upper
assert not local(hop(lower^48))
counts=(sum(local(s) for s in states),sum(bin(s).count("1")==6 for s in states),
        sum(local(s) and not local(hop(s)) for s in states))
assert counts==(64,comb(12,6),16)
print("4096 basis states; local, total six, lost local flags",counts)
