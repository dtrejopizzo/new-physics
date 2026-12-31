from fractions import Fraction as Q
B=Q(7,5)
g=(Q(3,5)*Q(4,5)*Q(3,5))**2/(2*B)
assert g/2==Q(324,21875)
c0=4*(4+5+4)*4
def step(c):
    return 2*(4*c+4)
c1=step(c0)
M=4*3*2
F=2*(c0+c1)+2*M
old=4*step(step(step(c1)))
def power(cal,transfer):
    cost=B*(cal+13*(transfer+2))
    k=0
    while cost**2>10**k*(g/2)**2:
        k+=1
    return k
a,b=power(old,old),power(c0,F)
assert a==20 and b<a
print("transfer coefficients",old,F)
print("rounded sufficient deficits 10^(-%d) and 10^(-%d)"%(a,b))
print("rounded radius ratio",10**(a-b))
print("normalized support margin",g/2)
