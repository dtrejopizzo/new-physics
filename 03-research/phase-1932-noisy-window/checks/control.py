from fractions import Fraction as Q
from itertools import product
S,D=8192,16047
p,t,e=Q(4999,10000),Q(1,5),Q(1,25)
ends=[Q(0),Q(9,10),Q(24,25),Q(99,100),Q(1)]
bound=Q(514,1000)
for l,b in zip(ends,ends[1:]):
    k=(t/b-Q(11,10)*t*t/b**2)*S/(S+1)
    assert 0<k<t/b and t*(2+e)<1-t
    V=max(0,max(0,p+l-1)**2-p*e)
    g=(k-t/b)*p*(p+e)+k*V
    vals=[p/b-11*Q(103,100)**2/(S*b*b)+(1-h)*eta*g-h*t*p/b
          for h,eta in product((Q(0),Q(1,50)),(Q(4,5),Q(1)))]
    assert min(vals)>bound
    print(l,b,'scaled lower in millionths',int(min(vals)*10**6))
assert 2*16384*Q(22,7)*Q(1,10**9)<(e/2-Q(9,1000))**2
margin=bound/S-Q(1,D)
assert margin>Q(4,10**7)
print('margin above',margin)
