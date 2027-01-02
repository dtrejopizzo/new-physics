from fractions import Fraction as Q
from itertools import product
def swap(a,i):
    return a[::-1] if i else a
P=list(product((0,1),repeat=2))
def D(a):
    return a[0]-a[1]
for a,b,c,d in product(P,repeat=4):
    k=sum((-1)**(i+j) for i,j in product((0,1),repeat=2)
          if (swap(a,i),swap(b,j))==(c,d))
    assert k==D(a)*D(b)*D(c)*D(d)
s=Q(97,100)
v=s**3*Q(9802,10000)
t=Q(13,100)
assert v*v*(t-t**3/6)**2>2*Q(8,100)**2
assert v*(1-t*t/2)*Q(12,13)*Q(707,1000)>Q(578,1000)
assert Q(354,1000)**2>Q(1,8)
assert Q(354,1000)-Q(35,100)*Q(9,10)<Q(4,100)
assert 5*4000+8*5000+40000==100000
for n,g,w,e in [(4000,5,100,20),(4000,4,100,12),(5000,8,200,16),
                (40000,4,200,32),(40000,6,235,50),
                (40000,3,200,18),(40000,12,235,200)]:
    assert 2*n*Q(g,w)**2>=e
print('256 swap coefficients, signal > .578, Gaussian penalized mean < .04 on calibration event')
print('100000 trials, calibration exponents 20/12, training 16, local 32/18, Gaussian 50/200')
