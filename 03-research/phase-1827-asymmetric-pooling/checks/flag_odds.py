from fractions import Fraction as F
g=F(4,15)
assert F(3,10)*F(5,3)*F(4,25)==F(2,25)
assert 2*F(2,25)**2/g/F(4,25)==F(3,10)
for m in (0,1):
    assert F(11+3*m,16)+F(127,100)*(1-m)+F(13,120)*m<=2
assert F(7,5)-2*F(2,3)==F(1,15)
margin=F(1,48)-F(17,120)**2
assert margin==F(11,14400)
print("quadratic minimum",margin)
for i in range(-19,20):
    x=F(i,20)
    for j in range(21):
        u=F(j,20)
        v=1-u
        D,E=(4*u+6*v)/25,4*(u-v)/25
        assert (1-x*x)*(1/(D+x*E)+1/(D-x*E))<=2/D
        a=u*x
        ratio=(1-x*x)*(F(4,15)/(1+2*a/3)+F(2,5)/(1-a))*F(3,2)
        assert ratio<=F(6,5)
print("819 rational endpoint-weight and imbalance pairs OK")
