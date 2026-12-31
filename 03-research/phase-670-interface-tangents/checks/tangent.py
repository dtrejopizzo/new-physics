from itertools import product
from fractions import Fraction as F
# Hermitian Pauli strings act by i^phase and xor on computational labels.
for b in range(4):
    S=2**b
    n=2*S
    basis=list(product(range(2),range(S),range(S)))
    def act(g,i):
        bit,x,z=g
        j=i%S
        return i^x, (bin(x&z).count("1")+2*(bin(z&j).count("1")+bit*(i//S)))%4
    for g,h in product(basis,repeat=2):
        trace=[0]*4
        for i in range(n):
            j,a=act(h,i)
            k,c=act(g,j)
            if k==i: trace[(a+c)%4]+=1
        assert trace[0]-trace[2]==n*(g==h) and trace[1]==trace[3]
    # scores for a computational basis readout
    score=F(0)
    for i in range(n):
        for g in basis[1:]:
            j,a=act(g,i)
            if j==i:
                assert a%2==0
                score+=F(4,n)
    assert score==4*(n-1)
    print(S,4*(len(basis)-1),score)
