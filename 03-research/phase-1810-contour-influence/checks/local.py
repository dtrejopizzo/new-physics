from fractions import Fraction as F
from math import factorial

def bits(x):
    return bin(x).count('1')
# Sign of moving the marked positions first versus a signed evolution.
for n in range(13):
    for mask in range(1<<n):
        if bits(mask)%2:
            continue
        inv=sum(i-j for j,i in enumerate(i for i in range(n) if mask>>i&1))
        parity=0
        toggles=0
        for i in range(n):
            if mask>>i&1:
                parity^=1
            else:
                toggles+=parity
        assert (inv-toggles)%2==0
print('even marked subwords through length 12 OK')
# Evaluate the exact parity law for rational cosines and all proper deletions.
for k in range(2,10):
    for c in [F(-1),F(-3,5),F(0),F(3,5),F(1)]:
        law=[F(0)]*(1<<k)
        for x in range(1<<k):
            if bits(x)%2==0:
                law[x]+=(1+c)/2**k
                law[x^(1<<(k-1))]+=(1-c)/2**k
        assert sum(law)==1
        for x,p in enumerate(law):
            assert p==(1+(-1)**bits(x)*c)/2**k
            for j in range(k):
                assert p+law[x^(1<<j)]==F(2,2**k)
    print('counters',k,'parity and deletions OK')
# Pulse frequency squared in units of (pi/2)^2: 1+3=4.
# Pair arithmetic for a+b sqrt(3), centered detuned Hamiltonian.
def mul(x,y):
    a,b=x
    c,d=y
    return (a*c+3*b*d,a*d+b*c)
H=[[(0,1),(1,0)],[(1,0),(0,-1)]]
for i in range(2):
    for j in range(2):
        v=[mul(H[i][t],H[t][j]) for t in range(2)]
        assert tuple(map(sum,zip(*v)))==(4*int(i==j),0)
# Distinct-time pairs have factors 1 or i. Higher word differences
# reduce to the top parity coefficient for every subset of complete pairs.
for k in range(2,8):
    for subset in range(1<<k):
        parts=[0]*4
        for x in range(1<<k):
            parts[bits(x&subset)%4]+=(-1)**bits(x)
        squared=(parts[0]-parts[2])**2+(parts[1]-parts[3])**2
        assert squared==(2**k if bits(subset)==k else 0)
print('detuned propagator square and ordered pair characters OK')
# Taylor majorant exp(L) with L=1 and zero marked low orders.
m=8
tail=F(1,factorial(m+1))/(1-F(1,m+2))
assert tail<F(31,10**7)
print('equal-order tail upper billionths',-(-tail*10**9//1))
