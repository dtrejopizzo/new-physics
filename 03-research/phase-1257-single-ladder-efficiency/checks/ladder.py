from fractions import Fraction as F
for k in range(1,129):
    b=[(-1)**j*F(k-j,k) for j in range(k)]
    assert 2*sum(t*t for t in b)+2*sum(s*t for s,t in zip(b,b[1:]))==1+F(1,k)
for w in range(16,151):
    L=w+2
    h=[(j*(L-j))**2 for j in range(L+1)]
    Z=sum(x*x for x in h)
    for q in range(w//4,3*w//4+1):
        assert 100000*h[q+1]**2*w>=Z
    for d in range(1,w//4+1):
        assert 3*w//4-d+2-w//4>=F(w,4)
print('128 score variances and interior widths 16 through 150 checked')
