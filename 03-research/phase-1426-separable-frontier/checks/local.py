from fractions import Fraction as F
r=-F(9,10)
t=F(98505,100000)**2
P,A,B=(1+r)**2/8,(1-r*r)/8,(1-r)**2/8
assert 2*P+4*A+2*B==1
J=P
for mass,w in [(B,F(1,4)),(A,F(3,4))]:
    a,b=1-w+t*w,t*w
    v=2*a*b/(a+b)+(1-t)*w
    assert v==w+t*w*(1-w)/(1-w+2*t*w)
    J+=mass*v
floor=4/(101000*J*10/9+2400)
clock=F(134598,10**9)
assert floor>clock
print(J,floor,10**9*floor//1,100*(1-clock/floor)//1)
