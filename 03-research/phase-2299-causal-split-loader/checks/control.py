from fractions import Fraction as F
q=F(1,2)
assert q**4==F(1,16)
total=0
for a in range(2,16):
    N=2**(20*a)
    M=2**(10*a)
    h=F(1,4*M*2**a)
    assert 4*M*h==F(1,2**a)
    assert h*h*N<=1
    for b in range(8,20*a//3):
        B=2**b
        assert B**3<N
        assert B**2*N<M**4
        assert F(B**10,N**5)<=F(B**12,N**4)
        total+=1
print(total,'scale comparisons and pair efficiency checked')
