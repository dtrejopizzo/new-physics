from fractions import Fraction as F
for L in range(1,15):
    D=1<<L
    for b in range(L+3):
        S=1<<b
        N=D**3+(D**4+S-1)//S
        total=0
        risk=F(0)
        for i in range(L//2+1):
            r=1<<i
            s=2*D//r
            k=min(S,s)
            bits=(k-1).bit_length()
            assert 2**bits<=S and bits<=D
            n=N//(4*r)
            assert n>=F(N,8*r)
            total+=2*n*(D+bits)
            risk+=F(r*s*s,k*r*r*n)
        assert total<=2*N*D
        assert risk<=F(96,D*D)
print('dyadic schedule and variance bound OK for L=1..14, bits=0..L+2')
