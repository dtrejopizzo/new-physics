from fractions import Fraction as Q
from math import gcd,isqrt
for d in range(2,10):
    for u in range(d):
        for v in range(d):
            residues=[(v*j)%d for j in range(d) if (j+u)%d==j]
            if u:
                assert not residues
            elif v:
                g=gcd(d,v)
                assert [residues.count(r) for r in range(d)]==[g if r%g==0 else 0 for r in range(d)]
                assert d//g>1
            else:
                assert residues==[0]*d
print('shift-phase residue tests 2..9')
for h,L in ((1,8),(2,12),(4,32)):
    t=8*h+24
    q=L+t
    n=q**(8*(L+1))
    M=n**(2*h+3)
    assert (L*M*n)**2<=n**(4*h+9)
    assert 4*h+9-3*t//4==-2*h-9
    assert 2*M>L*n**(2*h+1)*(n+2)
    m=M*sum(n//q**j for j in range(1,L+1))
    d=isqrt(m-1)+1
    assert (d-1)**2<m<=d*d and m<=L*M*n
    floor=1-Q(1,q)-Q(3,L)
    assert floor>0 and d*d>n**h
    print(h,L,q,'compression lower',floor,'dense coding qubits per direction',(d-1).bit_length())
