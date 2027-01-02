from fractions import Fraction as F
count=0
for i in range(1,16):
    r=F(i,16)
    for j in range(1,16):
        u=F(j,16)
        lam=r*r/(r+u)
        for L in (0,1,4,16,64,256):
            delta=min(r,u/(1+L*u))/4
            p=1-u/2
            q=p+delta
            assert 1-r<=p/q<=1 and (p/q)*q==p
            assert 1-q>=u/4 and L*delta**2/u<=F(1,16)
            assert u+(1-u)*r>=(r+u)/2
            if 2*L*lam>1:
                assert u*u/(1+L*u)<=2*r*r/(2*L*lam)
            count+=1
print(count,'rational transmission and budget checks passed')
# Also test the exact square-root branch with 1+Lu a perfect square.
for k in range(1,33):
    u=F(1,2)
    L=2*(k*k-1)
    r=F(1,5)
    delta=min(r,u/k)/4
    assert delta**2==min(r*r,u*u/(1+L*u))/16
    assert L*delta**2/u<=F(1,16)
print('32 exact square-root contrasts passed')
