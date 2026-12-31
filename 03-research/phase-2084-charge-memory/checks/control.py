from fractions import Fraction as F
n=0
for i in range(1,15):
    for j in range(-14,15):
        a=F(i,16); b=F(j,16)
        assert b*b+(1-a*b)**2/(1-a*a)==1+(a-b)**2/(1-a*a)
        n+=1
# Pure-loss link. eta=q^4, exp(delta)=r in [q,1/q].
m=0
for k in range(1,64):
    q=F(k,64)
    for r in (q,1,1/q):
        eta=q**4
        a=q*q*r;b=q*q/r
        assert 1-a*a>=1-q*q
        # |2 sinh delta| <= 2 |delta| exp(|delta|).
        assert 4*eta/(q*q*(1-a*a))<=4*q*q/(1-q*q)
        assert (a-b)**2/(1-a*a)==eta*(r-1/r)**2/(1-eta*r*r)
        m+=1
print('completion checks',n,'loss contractions',m)
# Example eta=1/2, p=3/4, local rank two, width one,
# two memory modes, kappa=gamma=1.
p=F(3,4);theta=F(1,1024)
assert 3*theta<=(1-p)/2
assert theta*(18+8*2+16*2/(1-p))<=F(1,2)
print('example decay exponent lower bound',theta/2)
