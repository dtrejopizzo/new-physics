from fractions import Fraction as F
n=50000
B=F(10125,2546)
def charge(a,m):
    w=a*a+2*a/F(12**m)+F(1,12**(2*m))
    return n*(F(16,33)*w)**2
def lower_test(tv):
    u=F(394,100)+2000*tv
    return u<2000 and B*(1-u/2000)**2>u
weak=F(1,1500)
assert 4*F(1,10**7)*(1/weak**2-1)<=1
plain=n*(F(16,33)*weak**2)**2
assert B-4*n*plain>F(397,100)
print('matched: all local even effects, independent > 3.97')
a=F(1,200)
assert 4*F(1,160000)*(1/a**2-1)<=1
assert charge(a,4)<F(77,10**7)
assert lower_test(charge(a,4)+F(1,10**6))
assert not lower_test(charge(F(6,1000),4))
print('four polynomial modes per line: record TV < 0.0000077')
free=20
spacing=n//free
mixed=plain+free*(F(16,33)*(weak+F(1,spacing)))**2
assert mixed<F(55,10**7)
assert lower_test(mixed+F(1,10**6))
print('20 free slots, matched elsewhere: record TV < 0.0000055')
print('both capped tests: independent > 3.94 with exception probability <= 1e-6')
