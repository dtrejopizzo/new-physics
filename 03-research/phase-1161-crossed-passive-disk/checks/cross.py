from fractions import Fraction as F
for D in (2,256):
    K=D**2+D
    assert 2*K*10**12<4**(8*K)
    u=F(1,3)
    v=F(2*D,3*(D+1))
    w=(3*u+v)/4
    risk=w/(100000*F(1,4)*F(3,16)*u*v)+F(4,10**7)
    assert risk<F(57 if D==2 else 46,100000)
    if D==256: assert 2*u*v>w
    print(D,risk,2*u*v/w)
# Unnormalized Gaussian integer phase sum, A=B=1
for x in (1,1j,-1,-1j):
    total=0
    moment=0
    for sig in (-1,1):
        for tau in (1,1j,-1,-1j):
            amp=tau-sig*x
            w=(amp*amp.conjugate()).real
            total+=w
            moment-=sig*tau*w
    assert total==16 and moment==8*x
print('four phase sums OK')
