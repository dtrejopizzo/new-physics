from fractions import Fraction as F
for j in range(101):
    U=(F(j-50,10),F(j%9-4))
    x=(F(1,3),F(-2,5))
    z=(-U[1],U[0]) if any(U) else (F(1),F(0))
    dot=lambda a,b:sum(i*j for i,j in zip(a,b))
    Q=tuple(i*dot(z,x)/dot(z,z) for i in z)
    a=1+F(j,1000)
    W=tuple(i-a*k for i,k in zip(U,x))
    assert dot(W,Q)==-a*dot(Q,Q)
for B in (10000,100000,1000000):
    for width in range(85):
        eps=F(width,10*B)
        lam=F(12,B)
        s=1/(1+F(1414213,1000000*B))
        r,t,o=[1/(1-d*eps) for d in (F(1,3),F(1),F(2,3))]
        assert s*(1-lam)*(r+t)<2
        assert s*(lam*o+(1-lam)*r)-1<=F(1414213,1000000*B)*s
print('101 exact reuse identities and 255 rational endpoint stresses OK')
