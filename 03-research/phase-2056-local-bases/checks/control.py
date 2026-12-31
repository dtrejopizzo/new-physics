from fractions import Fraction as F
from itertools import product
b=F(54,1000)
j=1-b
C=b*j
z=[-1/j,1/b]
s=sum(z)/2
def info(t,u):
    d0=1+t*(s+z[0])
    d1=1+t*(s+z[1])
    dm=(d0+d1)/2
    assert dm>0 and d0>0
    local=4*u*u/C*(j*j/d0+b*b/d1+2*C/dm)
    loss=4*u*u*(d1-d0)**2/(d0*d1*(d0+d1))
    deph=4*u*u/C*(j/d0+b/d1)
    whole=16*u*u/(2*C+2*t*(1-2*b))
    assert local+loss==deph and local<deph<whole
    return local,deph,whole
def cells(t,u,a,c):
    # cosine/sine pairs for both axes
    total=0
    for bits in product((0,1),repeat=4):
        D=F(1);V=F(0)
        for k,(x,y) in enumerate([a,c]):
            assert x*x+y*y==1
            l,r=[z[i] for i in bits[2*k:2*k+2]]
            D+=t*((l+r)+x*(l-r))/2
            V+=u*y*(l-r)
        total+=b**sum(bits)*j**(4-sum(bits))*V*V/D
    return total
axes=[(F(1),F(0)),(F(0),F(1)),(F(3,5),F(4,5)),(F(-5,13),F(12,13))]
for x in (214922,214927):
    t=F(9*x,20*10**6)
    u=F(9*19048,40*10**6)
    L,Q,W=info(t,u)
    for a,c in product(axes,repeat=2):
        assert (cells(t,u,a,c)==L)==(a==c==axes[1])
        assert cells(t,u,a,c)<=L
# All denominators d0,d1,dm and whole denominator increase with t.
assert s+z[0]>0
low=info(F(9*214927,20*10**6),F(9*19048,40*10**6))
high=info(F(9*214922,20*10**6),F(9*19050,40*10**6))
for i in range(3):
    print('scaled Fisher billionths',i,low[i]*10**9//1,1+high[i]*10**9//1)
for i,k in [(1,0),(2,1),(2,0)]:
    print('ratio millionths',i,k,low[i]*10**6//high[k],1+high[i]*10**6//low[k])
