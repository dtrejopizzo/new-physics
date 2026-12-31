from fractions import Fraction as F
q=F(1,2)
for D in (1,2,4,8,16,32):
    w=[(1-q)*q**k/(1-q**(D+1)) for k in range(D+1)]
    plus=sum(w[1:])
    minus=sum(w[:-1])
    assert sum(w)==1 and plus==q*minus
    assert minus-plus==w[0]-w[-1]
    lower=q*minus**2
    assert lower<plus and minus<1 and sum(i*x for i,x in enumerate(w))<1
    if D==4:assert (plus,minus)==(F(15,31),F(30,31))
    print(D,'classical lower, forward, reverse, gap lower',lower,plus,minus,minus-plus)
w=[F(n,20) for n in (6,2,1,8,3)]
assert sum(w)==1 and sum(k*x for k,x in enumerate(w))==2
assert max(max(x/y,y/x) for x,y in zip(w,w[1:]))==8
print('equal exposure',1-w[0],1-w[-1],w[0]-w[-1])
