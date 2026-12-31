from fractions import Fraction as F
x=[F(i,64) for i in (0,1,4,16,32,64)]
y=[0,4,3,2,1,0]
norm=sum((b-a)*(u*u+u*v+v*v)/3 for a,b,u,v in zip(x,x[1:],y,y[1:]))
s=[0]+[(v-u)/(b-a) for a,b,u,v in zip(x,x[1:],y,y[1:])]+[0]
jumps=list(zip(x,[b-a for a,b in zip(s,s[1:])]))
def logsum(z):
    r=(z-1)/(z+1)
    return 2*sum(r**i/i for i in range(1,43,2))
def lower(z,w):
    if not z:
        return 0
    k=0
    while z<1:
        z*=2
        k-=1
    return w*(logsum(z)+k*logsum(F(2)))-abs(w)*(1+abs(k))*F(3,3**43)
I=sum(lower(a+b,u*v*(a+b)**3/6) for a,u in jumps for b,v in jumps)/norm
cross=I/(2*F(22,7))-F(1,100)/3
contrast=4*cross**2
v=contrast*F(9,10)**3*(1-F(1,8*10**6))
from math import factorial
z=50000*v*v/128
tail=1/sum(z**k/factorial(k) for k in range(50))
risk=4*(2/(50000*(3*v/4)**2)+4*tail)
print('norm squared',norm,'peak squared',16/norm,'slope squared',256**2/norm)
for name,z in [('kernel',I),('cross',cross),('contrast',contrast),('effective',v),('Fisher',v*v)]:
    print(name,'lower ppm',int(z*10**6))
print('squared chord risk upper ppm',-(-risk*10**6//1))
assert cross>0 and risk<F(1,100)

assert 100000*F(1,2000)**2<F(159,1000)**2
print('separate risk lower ppm',1682000)
