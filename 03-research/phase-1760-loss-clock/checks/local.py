from fractions import Fraction as F
n=64
R=1000
K=32
tail=F(4,27*K**3)/(1-F(1,K*K))**2
assert tail<F(1,100000)
for eta,z in [(F(4,5),F(185,10000)),(F(999,1000),F(148,10000))]:
    q=eta-tail
    u=1-tail
    w=[1-(F(n,8)+F(7,8)*abs(i-n//2)+1)/R for i in range(n)]
    D=sum(x*x for x in w)
    H=1-eta*z
    trace=u*u*(q*(1-z)+z/n*(q*D*H**(n-1)+q*q*(1-z)*(sum(w)**2-D)*H**(n-2)))
    assert trace>4*eta/3
    if eta>F(9,10):assert trace>F(4,3)
    print(eta,'lower floor, matched upper ceil x1e6',int(trace*10**6),-int(-4*eta*10**6//3))
