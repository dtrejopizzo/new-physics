from fractions import Fraction as Q
from math import isqrt
# Gray traversal, control distances and binary feedback phases
swaps=0
for r in range(1,10):
    n=1<<r
    gray=[i^(i>>1) for i in range(n)]
    assert sorted(gray)==list(range(n))
    for i,j in zip(gray,gray[1:]+[0]):
        x=i^j
        assert x&(x-1)==0
        swaps+=2*(2*x.bit_length()-1)
for k in range(1024):
    signed=k if k<512 else k-1024
    weights=[1<<j for j in range(9)]+[-512]
    assert sum(w*((k>>j)&1) for j,w in enumerate(weights))==signed
    for j,w in enumerate(weights):
        assert (w*(1<<(10-j)))%1024==0
        assert (w*(1<<(9-j)))%1024==512
def cross(a,b):
    wires=list(range(a+b))
    entries=[]
    for j in range(b):
        for t in range(a+j-1,j-1,-1):
            entries.append((wires[t],wires[t+1]))
            wires[t],wires[t+1]=wires[t+1],wires[t]
    assert sorted(entries)==[(i,a+j) for i in range(a) for j in range(b)]
    assert wires==list(range(a,a+b))+list(range(a))
    return 2*len(entries)
prep=1023+3*1022+swaps
charge=2*(6+4)+cross(4,3)+9
site=charge+3*(3+3)+cross(3,60)+90
pilot=charge+6
print('prep per register, charge, site, pilot',prep,charge,site,pilot)
for B,m,base,target in [(160,600,207390,14410),(250,384,185779,13640)]:
    gates=3*B*(prep+10)+96000*site+4000*pilot
    tv=Q(3*B*4,2**36)
    assert tv<Q(1,10**7) and Q(gates,10**13)<Q(1,100000)
    delta=Q(25*2,2**36*m)
    upper=Q(base,10**9)+4*Q(57,1000)**2*tv+4*Q(57,1000)*delta
    assert upper<Q(target,10**6)**2
    print(B,gates,'rms upper millionths',isqrt(int(upper*10**12))+1,'threshold',target)
