from fractions import Fraction as F
# (1+x/K)^K <= exp(x) <= 1/(1-x) for 0<x<1
x=F(2,100)
assert 1/(1-x)-1<F(1,40)
assert (1+F(1,20))/(1-F(1,20))==F(21,19)<2
assert F(1,10)/(1-F(1,20))==F(2,19)
assert 1-2*F(1,20)-F(1,4)==F(65,100)
print("square inverse powers: moving",2*4,"static",2)
