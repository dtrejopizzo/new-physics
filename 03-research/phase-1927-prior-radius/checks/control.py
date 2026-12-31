from fractions import Fraction as Q
def atan(z):
    v=sum((-1)**i*z**(2*i+1)/(2*i+1) for i in range(16))
    return v,v+z**33/33
a,b=atan(Q(1,5))
c,d=atan(Q(1,239))
lo,hi=16*a-4*d,16*b-4*c
def series(y):
    z=(y-1)/(y+1)
    assert 0<=z<=Q(1,3)
    l=2*sum(z**(2*i+1)/(2*i+1) for i in range(20))
    return l,l+2*z**41/(41*(1-z*z))
def log(y):
    n=0
    while y>2:
        y/=2
        n+=1
    return [n*a+b for a,b in zip(series(Q(2)),series(y))]
slope=Q(1,2)-Q(15293,10**6)
assert slope>Q(1,4)+Q(1,6)
l,u=log(Q(4,3))
assert Q(287682,10**6)<l<u<Q(287683,10**6)
x=Q(1,100000)
alpha=2*x
assert alpha>100*x*Q(15293,10**6)
assert Q(1936,10**6)/100<alpha
a=Q(1,650000)
l,u=log(1+1/a)
assert (u-1/(1+a))*a*(1+a)<2*x
assert Q(23,24)*l*l*a*(1+a)/(4*hi)>alpha
print('slope lower',slope,'half-radius log in millionths',287682,287683)
print('x',x,'alpha',alpha,'strict squared risk bracket',Q(1,2),Q(99,100))
