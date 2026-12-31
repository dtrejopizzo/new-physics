from fractions import Fraction as F
a=F(3,4)
b=1-a
q=F(12,25)
v=2*q
k=(1+2*v)/12
assert k*k/q+(v-k)**2/(1-q)>1
def law(v):
    return (11-4*v+20*v*v)/27
for i in range(10,101):
    v=F(i,100)
    k=(1+2*v)/12
    c=[v,v,F(1)]
    h=[b/(3*a)*(x/k-1) for x in c]
    assert sum(h)==1 and min(h)>=0
    assert sum(y*x*x/(3*a*y+b) for x,y in zip(c,h))==law(v)
    assert law(v)-(1+2*v*v)/3==2*(1-v)**2/27
assert law(F(99608,100000))<F(191,192)<law(F(99609,100000))
print('91 allocation identities, high-q bound and visibility crossing OK')
