from fractions import Fraction as F
B=2496
N=39*B
r=F(3,20)
t=F(817,1000)
L=1/(1/r**2+40*B*7*(1+r*r/F(3,5))/(2*62**2))
assert 126*19+12<=B and B*108>=2**18
assert B*54<2**18
assert 5*3*28*9==9*5*12*7
assert F(5*28*9+9*12*7,16*63)==2
for k in (0,2,3):
    z=F(1,12)
    def upper(u):
        s=3*z/(2+z)+6*(u-z)/(2+z)**2+F(1,B)
        return (1+r*r)/N+2*t*t*(F(819,2)+F(315,2)*s+k)/N+2*(1-t)**2*r*r*(1-2*u)
    print(k,-(-10000*max(upper(0),upper(F(1,4)))/L//1))
# Each nonidentity Pauli insertion at one site has norm-one matrix.
# Equal-product rays have twice its mean, coordinate wedges give integers.
assert 6*9*2==108
assert 25*28==700 and 81*12==972
print('sixfold report grid, maximum absolute sum',54*B)
