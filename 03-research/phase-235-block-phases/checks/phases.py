from fractions import Fraction as F

def margin(b):
    K = 4*b**4
    return 2*K*K-(F(1,4)-K)**3

assert margin(F('.348521')) < 0 < margin(F('.348522'))
b = F(1,4)
k = 2*b*b
m = F(1,4)-k*k
assert (m+k)**2 > m*m+2*k*k
assert F(1,2)+k == F(5,8)
print('commuting example: 5/8 exceeds the best zero-phase score at x=y=0')
print('necessary coherence root in (0.348521, 0.348522)')
