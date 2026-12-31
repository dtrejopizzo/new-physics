from fractions import Fraction as F
b = F('.493')
k = 2*b*b
p = F(1,4)+k*k
eta = F('.86')
assert F('1.4142')**2 < 2 and F('1.7321')**2 > 3
lo = eta*(p+F('1.4142')*k)
hi = eta*(F(1,2)+3*F('1.7321')/8)
assert lo > F('1.009') and hi < F('.989')
print('uniform visibility 0.86: full > 1.009 and restricted < 0.989')
for i in range(101):
    t = F(i,100)
    assert F(27,16)-(1+t)**3*(1-t) == (t-F(1,2))**2*(t*t+3*t+F(11,4))
print('101 polynomial controls')
