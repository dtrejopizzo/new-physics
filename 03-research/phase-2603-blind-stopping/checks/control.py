from fractions import Fraction as F
t=F(1,2048)
exponent=t/64-16*t*t
assert exponent==F(1,262144)
assert 2**23*exponent==32
union=F(8,2**32)
assert union<F(1,10000)
risk=F(1,64)+4*union+F(1,256)
assert risk<F(1,16)
assert F(128,2**16)==F(1,512)
print(exponent,union,risk)
