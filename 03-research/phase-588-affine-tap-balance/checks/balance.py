from fractions import Fraction as F
H=5*10**8
stretch=1+F(1,10**7)
A=F(44,7)*2**57/2**21
assert stretch*(A+H)<434*10**9
assert stretch*(F(3,2)*A+2*H)+H<660*10**9
assert H-50>10**6
assert F(48,H)<F(1,10**7)
assert F(39,10**6)<F(4,10**5)
assert F(2,100)*13>F(1,4)
M=F(1,10**45)
eps=F(1,10**21)
err=868*10**9*(13*M*(660*10**9)**2/2+eps)
assert err<F(4,10**9)
print('area residual upper attounits',int(err*10**18)+1)
print('peak sensor coefficient before gain',26*32*10**6)
