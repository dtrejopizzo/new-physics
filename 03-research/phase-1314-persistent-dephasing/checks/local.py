from fractions import Fraction as F
r=F(3,10)
h=1-r*r
N=98667
def floor(t):
    b=2*t+(N-2)*(2*t-t*t)
    return 1/(1+r*r*(N+3*b)/40)-F(50*4,10**9)
for t in (F(0),F(1,400),F(1)):
    e=t*r*r*h/(800*(1+h))
    a=(1+t*r*r/(1+h))/800
    assert a*h-h/800==e==(1+t*r*r)/800-a
    assert 0<=a*400<=1
    print('retention',t,'binary distance',e,'risk floor millionths rounded down',floor(t)*10**6//1)
assert floor(F(1,400))>F('.004415')
assert floor(1)<F('.004415')
