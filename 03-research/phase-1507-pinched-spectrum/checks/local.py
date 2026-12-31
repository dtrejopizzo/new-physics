from fractions import Fraction as F
from math import comb,factorial
def spectra(m,j):
    d=comb(m,j)
    if d==6:return [(1,4,1)]+[(1,0,-1)]*3+[(1,-2,1)]*2
    return [(1,d-1,0)]+[(1,-1,0)]*(d-1)
def design(k):
    for l in range(k+1):
        for h in range(5-k):
            m,j=4-l-h,k-l
            for co in spectra(m,j):
                yield l,h,m,j,F(comb(4,l)*comb(4-l,h),comb(4,k)),co
t=F(2,5)
p=(1+t)/2
q=1-p
z=t/p**2
zp=(1-t)/(2*p**3)
for w in (F(0),F(1,2),F(9,10),F(1)):
    A=4/(1-t*t)
    B=C=F(0)
    for l,h,m,j,f,co in design(2):
        _,b,c=co
        r=b*z+c*z*z
        s=w*zp*(b+2*c*z)
        y=f*q**(l+h)*p**m/(1+w*r)
        A+=y*s*s
        B+=y*r*s
        C+=y*r*r
    print(w,int(10**6*25/A),int(10**6*25/(A-B*B/C)))
    if w==F(9,10):assert 25/A<F("3.848") and 25/(A-B*B/C)>F("4.887")
V=F('.2203')
for r in range(5):
    def var(x):
        return ((2+r)*x-(2+2*r)*x*x)/4+x*x*r*(4-r)/12
    l=F('.398')
    # Quadratic Bernstein coefficients on [l,t].
    c=[var(l),2*var((l+t)/2)-(var(l)+var(t))/2,var(t)]
    print(r,max(c))
    assert max(c)<=V
    f=(t+t*(1-t)*r/4-l*l*r*(r-1)/12)/4
    A2=t*t+(2*t*(1-t)+(3*r*t*(1-t)-r*(r-1)*l*l)/12)/4
    bound=f+(A2-f)**2/(4*(l-V))
    print('residual',int(bound*10**6))
    assert bound<F('.171')
N=100000
assert sum(F("16.2")**j/factorial(j) for j in range(50))>10**7
assert F('.171')/(N*F('.38')**2)+F(1,10**7)<F('.00346')**2
assert (V/N)*25<F('.000056')
print('joint margins passed')
d=F('.000802')
assert F('.398')**2<F('.992')*t*t
assert (F('.399198')-d)**2<=F('.992')*t*t
risk=25/(N/V+1/d**2)
assert risk<F('.000013')
print('shrunken risk upper in billionths',-(-risk//F(1,10**9)))
