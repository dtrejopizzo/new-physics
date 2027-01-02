"""Exact inequalities, using CR2669 margins and SQ2668 allocation."""
from fractions import Fraction as F
ep=F(1,10**10)
m=F(636,1000)
assert F(64,100)-8*F(16,50000)>m
N=100000
assert 2*(17999+4*8000)+2==N
assert F(2,17999)+F(1,16000)<F(132,10000)**2
assert F(2,8000)<F(159,10000)**2
assert (F(291,10000)/m)**2+F(9,100)*(N*ep)**3<F(46,1000)**2
b=F(3,10)
def risk(A):
    return F(9,4)/(9/(2*b*b)+96*N*A*A/(1-ep))
def ratio(A):
    return F(9,10)*(1-ep)**2*m*m/(8*24*A*A)
for A in (F(5,1000),F(3,100)):
    print('cap',A,'squared risk floor x 1e6 rounded down',int(10**6*risk(A)),
          'local factor x 100 rounded down',int(100*ratio(A)))
assert risk(F(5,1000))>F(88,1000)**2
assert ratio(F(5,1000))>75 and ratio(F(3,100))>2
