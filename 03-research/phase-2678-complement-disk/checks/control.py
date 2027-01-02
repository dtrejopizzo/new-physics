from fractions import Fraction as F
def gamma(s,j,y):
    phase=(1j if not s&1 else -1j) if y and j==0 else 1
    return s^(1<<j),phase*(-1)**bin(s&((1<<j)-1)).count("1")
def G(s,y):
    a=1
    for j in reversed(range(4)):
        s,b=gamma(s,j,y)
        a*=b
    return s,a
S=[s for s in range(16) if bin(s).count("1")==2]
assert len(S)==6
for s in S:
    t,x=G(s,False)
    u,y=G(s,True)
    assert t==u==15-s
    assert x*G(t,False)[1]==y*G(t,True)[1]==1
    assert x*G(t,True)[1]==-y*G(t,False)[1]
for i in range(4):
    assert sum((s>>i)&1 for s in S)==3
    for j in range(i):
        assert sum(((s>>i)&1)*((s>>j)&1) for s in S)==1
b=F(1,10)
N=100000
d=F(16*10,2000**2)
e=10*d+d*d
assert e<F(401,10**6) and (1-e)**2>F(999,1000)
assert 3*(1-2*F(1,2)+F(1,3))==1
prior=3*16*F(1,2)/b**2
lo=4/(prior+2*N/(3*(1-b)))
hi=F(4,N)+2*e**2
assert hi<F(40321,10**9)<F(523,10**7)<lo
assert hi/lo<F(78,100)
print('six complement states OK; passive lower',lo,'paired upper',hi,'ratio < 78/100')
