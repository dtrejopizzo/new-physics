from fractions import Fraction as F
N=100000
upper=F(2467214,10**6)
for k,j in [(3,55),(4,99)]:
    g=F(16,255)*F(198,100)**k
    q=F(j,100)
    assert g<q<1 and (q/g)**j*((1-q)/(1-g))**(100-j)>2
    def root(x):
        l,h=0,10**8
        while h-l>1:
            i=(l+h)//2
            if F(i,10**7)**2<=x: l=i
            else: h=i
        return F(l,10**7)
    r=F(7,10)
    signal=(q+r)/(1+r)
    pilot=(1+q)/2
    bound=((1+root(1-r*r))*root(1/signal)+r*root(1/pilot))**2/4
    assert bound>F(1458,1000)
    print('bits',k,'q upper',q,'adaptive normalized asymptotic lower floor ppm',int(10**6*bound))
    if k==3:
        for n in (50000,60000):
            low=N/(n*q*F(8,7)+1536)
            print('signals',n,'lower floor ppm',int(10**6*low))
            assert low>upper
assert F(14143,10000)**2>2
assert (1+F(14143,10000))**2/4<F(1458,1000)
