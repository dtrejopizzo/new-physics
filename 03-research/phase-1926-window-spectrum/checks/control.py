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
for x,k,s in [(Q(1),0,Q(2,3)),(Q(1,100),6,Q(1,600)),(Q(1,1000),9,Q(1,9000))]:
    upper=(x+s)*(1/(6+s)+(log(1+6/s)[1]-6/(6+s))/(2*lo))
    lower=Q(1,2)
    if k:
        a=x/k
        l,h=log(1+1/a)
        assert (h-1/(1+a))*a*(1+a)<=x
        lower=Q(23,24)*l*l*a*(1+a)/(2*hi)
    assert 0<lower<upper<1
    print(x,'probability in millionths',int(lower*10**6),-(-upper*10**6//1))
