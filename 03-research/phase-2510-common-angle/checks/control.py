from fractions import Fraction as F
from math import comb
def low(n,k,p):
    a,b=p.numerator,p.denominator
    return F(sum(comb(n,j)*a**j*(b-a)**(n-j) for j in range(k)),b**n)
def expminus(x):
    assert x>0
    a=t=F(1)
    for i in range(1,61):
        a*=x/i
        t+=a
    return 1/t
def shortage(mu,k):
    assert mu>k
    return expminus((mu-k)**2/(2*mu))
e=s=F(98,100)
D=F(2,10000)
p=4*e**10*s/81
x=(1-e)*(1-e*s)
bias=F(3,100)
err=F(5,10000)
limit=F(16,10000)
risk=2*(limit/(1-D)+err)/(1-bias)
floor=(1-bias)*F(66,1000)*(1-risk)/((1+x)**2*(1+4*x))-err-D/p
power=2*(F(80,10**6)/(1-D)+err)/(1-bias)
q=(1+bias)*(F(1,2)+(F(237,10000)+F(3,4000)-F(1,2))/(1+4*x)+3*(1-e)*(1-e*s)+power)+err+D/p
print(floor*1000000//1,q*1000000//1+1)
assert risk<F(44,10000) and floor>F(577,10000) and q<F(36,1000)
bad=[low(30000,2,D),low(6000,3,limit),low(18000,10,(1-D)*e**6/9/80)]
a=max(bad)+low(1650,77,F(577,10000))
b=1-low(1650,77,F(36,1000))+4*expminus(175*F(19,100)**2)
b+=2*shortage(9000*(e**6/18-D),350)
b+=shortage(46000*(p-D),1650)
for n,k,v in [(30000,2,3),(6000,3,80),(18000,10,120)]:
    b+=1-low(n,k,F(v,10**6))
print('Bounds per million',*[v*10**6//1+1 for v in (*bad,a,b)])
assert max(a,b)<F(1,20)
u=1-e
p0=6*e**8/216
r=2*F(975,1000)*F(95,100)/(6+8*u*u+16*u**4)
assert r>F(308,1000)
assert 2*D/p0<F(17,1000)
assert F(1)-F(1,2)*F(120,100)**2+F(120,100)**4/24>0
t=F(120,100)
assert t-t**3/6+t**5/120-t**7/5040>F(93,100)
assert F(26,1000)-F(26,1000)**3/6>F(1,39)
margin=F(308,1000)*F(93,100)-F(142,100)*F(17,1000)
tail=2*low(9000,169,p0-D)+2*expminus(169*margin**2/2)
print('exact shortage with angular tail',tail*10**6//1+1)
print('combined alternative', (b+tail)*10**6//1+1)
joint=max(max(bad),low(1650,77,F(577,10000)))+4*expminus(175*F(19,100)**2)+tail
assert joint<F(5,100) and b+tail<F(5,100)
print('joint upper per million',joint*10**6//1+1)
from collections import Counter
terms=Counter()
for left in ['B',0,1,2,3]:
    for right in ['B',0,1,2,3]:
        counts=[bin(m).count("1") for m in (left,right) if m!='B']
        terms[2*len(counts)]+=1
        if sum(counts)==4:
            terms[0]+=5
assert terms=={0:6,2:8,4:16}
print('Acceptance coefficients', sorted(terms.items()))
