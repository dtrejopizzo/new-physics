"""Rational bounds for a batch-independent coherent perturbation."""
from fractions import Fraction as F

eta=F(4,5)
p=F(13,20)
q=1-p
a,b=[z*(p*p-q*q)/(p**4+q**4) for z in (p*p,-q*q)]
w2=(1-a)**2+(1-b)**2
assert a*a+b*b<F(49,100) and w2<F(169,100)
mass=eta**4*p*p*q*q/2
assert mass==F(8281,781250)>F(1,100)
assert 2*(eta/2)**2*w2/mass<8**2
assert 2*4**2<6**2
delta=F(1,25000)
per=2*6*8*16*2*delta
root=eta*F(7,10)+2*per
J=root**2/(2*eta**2)
print('residual squared coefficients',w2,'nominal minimum',mass)
print('commutator per block',per,'root per sqrt block',root,'J cap',J)
assert J<F(51,100)<F(5,9)
