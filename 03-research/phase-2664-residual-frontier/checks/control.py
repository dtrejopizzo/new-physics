"""Exact interval example r in [1,2], dimensionless S=1."""
from fractions import Fraction as Q
z,o=Q(0),Q(1)
def moments(nodes):
    a=b=0
    for (x,y),(t,v) in zip(nodes,nodes[1:]):
        h=t-x
        assert abs(v-y)<=h
        a+=h*(y+v)/2
        b+=h*((1-x)*(y+v)/2-h*(y+2*v)/6)
    return a,b
assert moments([(z,z),(Q(1,4),Q(1,4)),(Q(3,4),-Q(1,4)),(o,z)])==(0,Q(1,32))
assert moments([(z,z),(Q(1,2),Q(1,2)),(o,z)])==(Q(1,4),Q(1,8))
c=Q(1,96)
B=c*Q(3,2)
a=B+c
assert B==Q(1,64) and a==Q(5,192)
assert a-2*B<0 and 2*(a-2*B)==-c
assert min(a-(a-B)/2,a-(a-2*B)/4)==Q(1,48)
print('critical tolerance coefficient',Q(1,32)*Q(2,3))
print('at c=1/96 immediate',B,'delay log(2)',Q(1,48))
for T in (Q(1,10000),Q(1,100000)):
    scale=1/(1+110*T)
    assert 32*B+4*T*a<=1 and (c+T*(1+2*a))*scale<=c
    lower=scale*B-T/2
    upper=(c+T)*Q(3,2)+T/8
    assert 0<lower<B<upper
    print('gap',T,'scaled immediate optimum in',lower,upper)
