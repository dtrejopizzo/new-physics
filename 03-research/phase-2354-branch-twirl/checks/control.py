from fractions import Fraction as F
p=F(7,10)
assert 4*p*(1-p)==F(9,10)**2+F(3,100)
assert (4*p+(1-p))/5*p+((4*(1-p)+p)/5)*(1-p)==F(548,1000)
cap=F(95,100)
count=0
for j in range(1,101):
    for k in range(1,j+1):
        lo,hi=F(k,100),F(j,100)
        scale=min(1,cap/hi)
        assert scale*hi<=cap and (scale==1 or scale*hi==cap)
        assert scale*lo<=scale*hi
        count+=1
assert F(85,100)*cap<F(85,100)
print("biased conditional probability 137/250; capped intervals",count)
