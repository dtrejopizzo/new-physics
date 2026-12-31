from fractions import Fraction as F
# Two signed energies -1,1 and vacancies 1/4,3/4.
def model(d,t):
    p=2*d-d*d
    v=(1-t)/4+3*t/4
    neg=(1-t)*(d/2-d*d*v)
    pos=t*(3*d/2-d*d*v)
    net=pos-neg
    q=p*v
    y=1-(1-p)*v
    c2=p*(1-p)*v*v
    both=(1-q)*y-c2
    w=1-q+y-2*both
    assert pos+neg==q and net==2*d*(t-F(1,4))-d*d*v*(2*t-1)
    assert w==v and 4*c2/w==4*q*(1-p)<=4*q*(1-q)
    return net
for j in range(10,101):
    d=F(1,j)
    assert model(d,F(1,8))<0<model(d,F(1,2))
    for i in range(1,64):
        model(d,F(i,64))
print('5915 rational signed exchange checks including sign brackets')
