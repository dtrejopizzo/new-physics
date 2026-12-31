from fractions import Fraction as F
def margin(b):
    K=4*b**4
    m=F(1,4)-K
    return (m-K)*(1-m)-4*K*K*m
lo,hi=416762293353,416762293354
assert margin(F(lo,10**12))>0>margin(F(hi,10**12))
assert 2*F(hi,10**12)**2<F(35,100)
a,b=F(22,100),F(28,100)
m=F(1,4)-b*b
assert a>F(1,4)-a*a
assert b*b*(b-m)<m*m*(a+m)
assert 2*b*(F(1,4)+b*b)>m
assert (2*a+F(1,4)-a*a)**2+F(1,16)<F(1,2)
assert F(1,8)-a*a>F(7,100)
assert F(1,2)*a**3*F(1,16)<F(7,100)*F(1,8)
print('global switch in trillionths',lo,hi)
print('all rational branch margins positive')
