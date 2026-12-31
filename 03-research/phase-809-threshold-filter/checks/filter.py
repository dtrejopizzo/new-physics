from fractions import Fraction as F
K=F(1,1024)
for j in range(1,257):
    c=F(j,256*4096)
    r=c*(3-4*c*c)
    w=r/(1+r)
    coeff=lambda z:w+(1-w)*z
    k=coeff(c)
    l=coeff(2*c*c-1)
    assert coeff(4*c**3-3*c)==0
    assert 0<k<=4*c<=K and -1+k<=l<0
    assert (1-k)**2*(1+10*k*k)<=1-k
    assert 32*72*k*k+16+4*2<=32
    assert 32*k*(32+1)<=2
    assert 8*k*k*2+2<=8
print('moment and induction grids',256)
for m in range(2,10):
    # Binary-angle sensor with fixed cosine coefficients.
    # Rational Laurent polynomials modulo the relation exp(i d)+exp(-i d)=2c.
    c=F(1,5000)
    w=(3*c-4*c**3)/(1+3*c-4*c**3)
    C=[F(1),c]
    for j in range(m):
        C.append(2*c*C[-1]-C[-2])
    h=[w+(1-w)*v for v in C]
    full=[F(1)]+[F(0)]*(m+1)
    short=full[:3]
    for i in range(m):
        u=F((-1)**i,i+2)
        def step(v):
            return [h[j]*(v[j]+u*(v[abs(j-1)]+(v[j+1] if j+1<len(v) else 0))) for j in range(len(v))]
        full,short=step(full),step(short)
        assert full[:3]==short
print('exact likelihood prefixes',sum(range(2,10)))
