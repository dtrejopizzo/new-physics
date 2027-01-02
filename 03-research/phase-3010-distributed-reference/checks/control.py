from math import comb,isqrt
from fractions import Fraction as Q
n=500
S=10**24
U=10**12
def rootterm(x,y,d):
    return isqrt(x*y*S*S)//d
def fixed(m):
    d=comb(n,m)
    def p(j,l):return comb(j,l)*comb(n-j,m-l)
    return [sum(rootterm(p(j,l),p(j+1,l),d) for l in range(m+1)) for j in range(n)]
def iid(a,b):
    f=[]
    row=[1]
    den=b
    for j in range(n):
        r=[(b-a)*x+a*y for x,y in zip(row+[0],[0]+row)]
        f.append(sum(rootterm(x*b,y,den) for x,y in zip(row,r)))
        row=r
        den*=b
    return [x*y//S for x,y in zip(f,reversed(f))]
def bound(w):
    # Exact leading principal determinants for the rounded path.
    def positive(t):
        d=2*S-t*(S//U)
        x,y=1,d
        for v in w:
            x,y=y,d*y-v*v*x
            if y<=0:return False
        return True
    l,h=0,2*U
    while h-l>1:
        t=(l+h)//2
        if positive(t):l=t
        else:h=t
    # weight rounding error <= (2n+1)/S, row sum <= twice that.
    assert 2*(2*n+1)*U<S
    return l-1,h
fixed_bounds={}
for m in [0,1,5,10,20,25,30,32,33,35,40,50]:
    fixed_bounds[m]=bound(fixed(m))
    print("fixed",m,*fixed_bounds[m])
random_bounds={}
for a in [1,3,5,10]:
    random_bounds[a]=bound(iid(a,100))
    print("iid percent",a,*random_bounds[a])
graph=Q(1441,10**6)-Q(22,7)**2/502**2
assert graph>0
for lo,hi in [fixed_bounds[32],random_bounds[5]]:
    assert graph+Q(hi,U)<Q(1604,10**6)
assert graph+Q(random_bounds[5][1],U)<Q(1566,10**6)
assert graph+Q(fixed_bounds[33][0],U)>Q(1604,10**6)
assert Q(random_bounds[1][1],U)<Q(2,100)/300
print('nominal comparison passes up to 32 fixed losses and at iid 5 percent')
