from fractions import Fraction as F
h=F('.077')
assert 2*h*h<F('.11')**2
s,k=F('.076'),F('.0029')
assert h-h**3/6>s and h**2/2-h**4/24>k
B=3/(2*F('.73'))*(1/s**2+2/(s*k))
assert B<19100
# 2 by 2 symmetric block of the unit diagonal certificate
assert 1+F(5,4)==F(9,4) and 1*F(5,4)-2*F(10,16)==0
assert F(4,3)**2/(24*12)==F(1,162)
assert 2*F(4,3)*18*B*F(6,10**9)<F(1,162)
print('uniform label TV > 6e-9 on finite phase grid for passive counts')
