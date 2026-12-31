from fractions import Fraction as Q
p=Q(1,4096)
lam=Q(1,65536)
v=p/(1-p)
z=Q(147,100)
assert lam/p<=Q(1,8) and 12*lam/v<=1
assert Q(1,8)+Q(11,360)<Q(1,6)
assert (1+Q(1,5)+1)**2*Q(30,4)<49
a=8/z**4/(1+v)-1-v
assert a>0 and a*a>=4*v+(1-v)**2/2 and z*z>2
print("thermal, inverse and two-step margins pass at z=147/100")
for n in range(1,11):
    N=2**n
    for k in range(1,N):
        # A dyadic root of unity and its opposite pair off.
        shift=N//(2*(k & -k))
        assert k*shift%N==N//2
for n in range(10,41):
    N=2**n
    M=N//(n*n)
    assert M>0 and 2*N<=4*n*n*M
print("2036 orbit differences and 31 list sizes passed")
