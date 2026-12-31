from fractions import Fraction as F
from itertools import permutations
from math import factorial
r=F(39,40)
def weights(p):
    return [sum(4-(i==j) for i in range(4) for j in range(4) if abs(p[i]-p[j+4])==d) for d in range(1,12)]
def value(w,x):
    return sum(a*x**d for d,a in enumerate(w,1))/60
def key(p):
    return sum(a*39**d*40**(7-d) for d,a in enumerate(weights(p)[:7],1))
p=max(permutations(range(8)),key=key)
w=weights(p)
old=weights([0,1,2,3,8,9,10,11])
print(p,w,old)
def mean(v):
    return F(4,45)*(F(48,25)*v-1)
for a in (w,old):
    print(int(value(a,r)*10**6),int(mean(value(a,r))*10**6))
def hinge(w):
    return tuple(sum((k-d)*a for d,a in enumerate(w[:k],1)) for k in range(2,9))
maxima=tuple(map(max,zip(*(hinge(weights(z)) for z in permutations(range(8))))))
assert hinge(w)==maxima
print('hinge maxima',maxima)
def upper(x):
    assert x>0
    return 1/sum(x**i/factorial(i) for i in range(50))
assert upper(F(10))<F(1,22000)
d=F(20,22000)
null=F(7,135)
assert mean(value(old,r))+4*d/3<null
assert mean(value(w,r))-4*d/3>F(695,10000)
for a in (w,old):
    for sign in (-1,1):
        n=next(i for i in range(10001) if mean(value(a,F(i,10000)))+sign*4*d/3>null)
        print('first above null per 10000',sign,n)
m=F(96,125)*r**7-2*d
x=m*m/2
wrong=15*upper(2000*x/(1+x))
pilot=9*mean(value(w,r))-4*d-F(1,2)
test=mean(value(w,r))-4*d/3-F(3,50)
gap=F(3,50)-null
assert min(m,pilot,test,gap)>0
for label,y in [('false positive',upper(140000*gap**2/F(4,3)**2)),('false negative',wrong+upper(60000*pilot**2/16)+upper(140000*test**2/F(4,3)**2))]:
    assert y<F(1,100)
    print(label,'ppm ceiling',-(-y.numerator*10**6//y.denominator))
