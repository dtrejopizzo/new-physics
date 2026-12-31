from fractions import Fraction as Q
w=[Q(1,2**(j+1)) for j in range(1,5) for _ in range(2)]
h=sum(x*x for x in w)
assert h==(1-Q(1,256))/6
q=Q(1,50)
N=1024
G=1-max(w)**2/(2*q*N*h)
upper=(1+q+1/G**2)/h
assert G>0 and upper<Q(62,5)<12*(1+Q(1,20))
print('prefix',h,'response floor',G,'scaled upper before clipping',upper)
for d in (Q(1,20),Q(2,3),Q(1)):
    for v in (d,q,2*d):
        assert v+d*d/v-2*d==(v-d)**2/v
    print('skew',d,'minimum noise',2*d)
