from fractions import Fraction as F
K=2*F(11,8)**2/(3*F(3,4)*F(5,8))
assert K==F(121,45)
v=2*100000*K*F(1,1280)**2
assert v<F(58,100)**2
print('K',K,'TV squared upper',v,'success below',F(79,100))
for n in range(2,100001):
    assert min(n//2,n-n//2)*3>=n
print('split checked through 100000')
