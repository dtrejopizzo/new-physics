from fractions import Fraction as F
c=F(1,4)+1/(3*F(314,100))
assert c<F(357,1000)
n=c/100000
assert 4*n*(1-n)<F(67,4679168)
print("transfer over T below",c,"photon cap below",n)
