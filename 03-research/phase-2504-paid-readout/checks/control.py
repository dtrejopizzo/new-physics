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
e,s=F(98,100),F(95,100)
D=F(2,10000)
p=4*e**10*s/81
x=(1-e)*(1-e*s)
assert F(66,1000)*F(998,1000)-D/p>F(60,1000)
assert F(1,2)+(F(237,10000)-F(1,2))/(1+4*x)+3*(1-e)*(1-e*s)+F(2,1000)+D/p<F(38,1000)
assert 2*D/(e**6/18)<F(1,100)
bad=max(low(30000,2,D),low(1000,9,1-e-D))
a=bad+low(1800,88,F(60,1000))
b=1-low(1800,88,F(38,1000))+4*expminus(175*F(19,100)**2)
b+=2*shortage(9000*(e**6/18-D),350)
b+=shortage(51000*(p-D),1800)
b+=1-low(30000,2,F(3,10**6))
b+=1-low(1000,9,F(25,10000))
print('Upper bounds per million: false certificate, false exclusion, miss',*[v*10**6//1+1 for v in (bad,a,b)])
assert a<F(1,20) and b<F(1,20)
