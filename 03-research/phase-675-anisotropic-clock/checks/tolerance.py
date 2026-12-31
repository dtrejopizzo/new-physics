from fractions import Fraction as F
B=2304
p=(F(B,3)-F(2,9)*(1-F(-1,2)**B))/B
V=56+56*p
for a in [F(1,100),F(1,25),F(1,20),F(2,25),F(1,10)]:
    lo=V-(64+72*p)*a
    hi=V+56*p*a
    mid=(hi+lo)/2
    tol=(hi-lo)/(hi+lo)
    ratio=F(43,42)*(F(1,4)+126**2*hi/mid**2)/((1-tol)**2*(F(1,4)+F(126**2,56)))
    ceil=lambda x: -(-10000*x//1)
    print(a,ceil(tol),ceil(ratio))
