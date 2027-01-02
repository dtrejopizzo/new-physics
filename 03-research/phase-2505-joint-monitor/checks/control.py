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
assert F(66,1000)*F(998,1000)-D/p>F(60,1000)
q=F(1,2)+(F(237,10000)-F(1,2))/(1+4*x)+3*(1-e)*(1-e*s)+F(2,1000)+D/p
assert q<F(35,1000)
assert 2*D/(e**6/18)<F(1,100)
bad=[low(30000,2,D),low(6000,71,1-e-D),low(6000,4,e*F(7,8)*F(2,1000)),low(18000,10,(1-D)*e**6/9/80)]
a=max(bad)+low(1650,78,F(60,1000))
b=1-low(1650,78,F(35,1000))+4*expminus(175*F(19,100)**2)
b+=2*shortage(9000*(e**6/18-D),350)
b+=shortage(46000*(p-D),1650)
for n,k,v in [(30000,2,3),(6000,71,6000),(6000,4,80),(18000,10,120)]:
    b+=1-low(n,k,F(v,10**6))
print('Upper bounds per million: monitor cases, joint false claim, miss',*[v*10**6//1+1 for v in (*bad,a,b)])
assert a<F(1,20) and b<F(1,20)
