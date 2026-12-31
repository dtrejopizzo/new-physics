from fractions import Fraction as F
# C1 >= 2 sqrt(2)/3, C2 <= 1/sqrt(2 pi), pi>3
ratio_sq=F(8,9)*6
assert 4*ratio_sq > F(23,5)**2
assert ratio_sq > F(20,9)**2
assert 4*(1-F(9,20))>2
for i in range(1,81):
    for j in range(1,161):
        c=F(i,40)
        t=F(j,40)
        assert 1/(4*c)-(1-c/t)/t==(t-2*c)**2/(4*c*t*t)
print('12800 exact rate identities')
print('optimized signed/positive information per RMS duration > 23/5 in the limit')
