from fractions import Fraction as F
g=12
loss=F(1,18)*(F(1,3*g**3)+F(1,6*g**2))
q=1-loss
assert 1-q*q<F(13,1000)**2
eta=F(19,20)
assert eta*eta*loss<F(9,1000)**2
assert 1-eta*q<F(224,1000)**2
assert F(224,1000)**2>1-eta>F(223,1000)**2
assert 1-(eta*q)**2<F(313,1000)**2
print('loss upper',loss,'ideal floor 987/1000, inefficient floor 767/1000, ceiling 777/1000')
