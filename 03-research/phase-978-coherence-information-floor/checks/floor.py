"""Exact local information constants for balanced phase calibration."""
from fractions import Fraction as Q
N=100000
eta=q=Q(4,5)
s=Q(3,5)
D=2*eta*q*s
floor=N*D**2/4
assert floor==Q(73728,5)
assert 1/floor < Q(83,10000)**2
assert 4*Q(1,10000)/D==Q(1,1920)
assert 2*eta*q*Q(1,2)>Q(1,2)
print("contrast",D,"information floor",floor,"variance ceiling",1/floor)
