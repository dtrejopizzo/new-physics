from fractions import Fraction as F
pi = F(22,7)
L = 8000000
step = F(1,100)
M = 65152*pi+1
assert F(1,100)+F(5,9) < 1
error = pi*(M/L + step/4)
score = F(446005,10**6)-F(16,25)*error
gap = score-F(227108,10**6)
assert gap > F(16,100)
assert pi**2 < 10
print("bins per fibre",2*L/step)
print("state error upper",error)
print("success lower ppm",int(score*10**6))
print("gap lower ppm",int(gap*10**6))
