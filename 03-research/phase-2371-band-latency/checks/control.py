from fractions import Fraction as F
# gamma <= 1/2, eta = gamma/64
assert 8*F(1,64)*(2+F(1,128))<F(1,2)
assert 4/F(628,100)<F(64,100)
print("response perturbation below half-gap; narrow-band factor below 0.64")
