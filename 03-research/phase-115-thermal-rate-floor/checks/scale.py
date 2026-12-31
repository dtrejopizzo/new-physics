"""Frequency in Hz, duration in seconds. Exact SI definitions."""
from fractions import Fraction as F
from math import factorial
k=F(1380649,10**29)
h=F(662607015,10**42)
theta=F(3,10)
nu=k*theta/h
assert 6250*10**6<nu<6252*10**6
def exp_upper(x):
    return sum(x**j/factorial(j) for j in range(25))+2*x**25/factorial(25)
assert exp_upper(F(347,100))<F(97,3)
assert nu*F(347,100)>2168*10**7
assert exp_upper(F(8,10))<F(138,62)
T=1/(8*nu)
assert T<20*F(1,10**12)
pole=1000/(2*F(22,7)*T)
assert pole>7950*10**9
print("thermal Hz",nu,"sufficient aperture upper seconds",T)
print("pole lower Hz",pole)
