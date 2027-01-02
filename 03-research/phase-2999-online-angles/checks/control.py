from fractions import Fraction as Q
N=11900
v=Q(169,60)**2/2
b=Q(16,5)
def exponent(t,x):
    return t*x*x/(2*(v+b*x/3))
assert exponent(N,Q(9,100))>11
assert N*Q(35,1000)**2/2>7
a=Q(353,1000)
assert a*a<Q(1,8)
loss=640
for i,c in enumerate([0,700,860,930,965,982]):
    t=320*2**i
    y=Q(c,1000)
    assert t*a*a*(1-y*y)>Q(44,10)*2*(v+b*a/3)
    loss+=(min(N,2*t)-t)*(1-y)
assert 2*a*Q(12,13)*(1-loss/N)>Q(555,1000)
assert exponent(N,a-Q(25,100))>11
assert 2*50000*Q(12,1000)**2>14
print('loss',loss,'null exponent > 7, coordinate exponents > 11, wedge exponents > 4.4')
assert 2*Q(12,13)*(a-Q(354,1000)*loss/N)>Q(555,1000)
assert 2*Q(9,100)**2<(Q(1,4)*(Q(54,100)-Q(54,100)**3/6))**2
assert N*Q(2,100)**2/2>2
