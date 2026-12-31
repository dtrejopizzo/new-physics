from fractions import Fraction as F
def H(k):
    return F(8,27*k**3)/(1-F(1,k*k))**2
t=F(99,100)*F(94,100)*(1-H(4))
a=F(94,100)*(H(18)+F(1,10**7))+F(6,100000)
n,M,h=50000,64,F(1,800)
u=(1-F(5,M*M))*(1-h*h/6)*(1-(n-1)*h*h/2)
v=1-(M*h)**2/2
c=10*(1+F(2,M))/(M*M*h*h*n)
intact=t*t/2*(u*u/(t+2*a+c)+v*v/(t+2*a))
pair=t*t/(2*(t-t*t/4+2*a))
for k,x in [('t',t),('a',a),('intact',intact),('pair',pair),('total',intact+pair)]:
    print(k,x*10**6//1,'millionths rounded down')
assert intact+pair>F(147,100)
z=F(999,1000)
noisy=t*t/2*((z*u)**2/(t+2*a+c+(1-z)/(n*h*h))+v*v/(t+2*a))+pair
print('with damping',noisy*10**6//1,'millionths rounded down')
assert noisy>F(146,100)
