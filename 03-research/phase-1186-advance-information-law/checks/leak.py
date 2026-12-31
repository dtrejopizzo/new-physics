from fractions import Fraction as F
# Four-qubit-label bits: first two shift bits then two phase bits.
def sym(x,y):
    return (bin((x>>2)&y).count('1')+bin((y>>2)&x).count('1'))%2
def step(x,v):
    return x^v if sym(x,v) else x
for x in range(1,16):
    assert {step(step(x,v),w) for v in range(16) for w in range(16)}==set(range(1,16))
for q,d in [(F(14,25),1),(F(83,100),2)]:
    a=F(4*d,15)
    i,n=q.numerator,q.denominator
    assert q>a
    assert ((q/a)**i*((1-q)/(1-a))**(n-i))**4>2**n
    print('quarter bit upper',d,q)
N=100000
n=N//2
P=F(1,4)
eta=P*F(1999,2000)
g=F(999,1000)
assert n*(1-g)**2 <= (1+g)**2
scale=N*P/4
err=scale*4*N*F(12,4**48)
assert err<F(1,10**18)
root=F(11179,100)
assert root**2>n*eta+1
hi=scale*2/g**2*(1/((n+1)*eta)-2/((n*eta+1)*root)+12/((n+1)*(n+2)*eta**2))+err
for q in [F(14,25),F(83,100)]:
    lo=scale*4/(N*P*q*F(8,7)+1536)-err
    assert lo>hi
    print('normalized lower floor ppm',int(lo*10**6))
print('normalized upper ceil ppm',int(hi*10**6)+1)
