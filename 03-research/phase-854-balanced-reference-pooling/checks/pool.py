from fractions import Fraction as F
c=F(10,11)
d=(1+3*c/4)/2
L=(1+F(702352223,708495360))/2
f=F(100000,92320)
# DSA3 uses the lower endpoint, not midpoint, for the negative variance term.
B=f*((7*d/c**2-8*(2*L-1)**2)/L**2-1)/2+100000*(1-L)**2/(4*L**2)
C=f*(F(3,2)+F(50,152)+(1+d/2)/(c*L)**2)
u=f/(8*32*(c*L)**2)
assert B+32*u<0
assert C+16*u+9*u*u/(-B-28*u)>F('3.94')
bound=C+12*u+9*u*u/(-B-32*u)
assert bound<F('3.923')
assert 2*F(13,8)**2+2*(F(33,32)/(c*L))**2<16
bits=11540*5+960+14
assert bits==58674 and bits*42<5250000
assert 2*5770*8+1==92321<2**17
print('upper before labels',bound,'bits',bits,'reads',bits*42)
