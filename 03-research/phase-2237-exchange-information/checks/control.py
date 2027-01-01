from fractions import Fraction as F

p, eta, tau = F(1,10), F(97,100), F(899,900)
c = eta/2
a, b = F(1,9000), F(1,1000)
assert a/(a+b)==p and 1-a-b==tau
d=18
m=288-d-4
x,y=1-p,p
for _ in range(d):
    x,y=((1-a)*x+b*y)*(1-eta/4),a*x+(1-b)*y
P=x+y
H=[p*P+(y-p*P)*tau**j for j in range(5,m+5)]
J=333*c*sum(h*h for h in H)/P
assert 333*300+64+36==100000 and J>2500
print('pass probability floor in millionths',int(P*10**6))
print('information lower bound floor in thousandths',int(J*1000))
print('separable upper',100000*p/4)
