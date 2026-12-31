from fractions import Fraction as F
B=2496
N=39*B
t=F(817,1000)
r=F(3,20)
L=1/(1/r**2+40*B*7*(1+r*r/F(3,5))/(2*62**2))
for delta in (F(0),F(1,1000),F(2,1000),F(3,1000)):
    C=19*(7-r*r-8*delta)*(F(1,3)-F(1,2*B))
    assert 4*C>13**2
    def risk(u):
        z=F(1,12)
        f=3*z/(2+z)+6*(u-z)/(2+z)**2+F(1,B)
        return 4*r*r*t*t*delta/300+(1+r*r)/N+2*t*t*(F(819,2)+F(315,2)*f+1)/N+2*(1-t+t*delta)**2*r*r*(1-2*u)
    print('loss',delta,'ratio ceiling /10000',-(-10000*max(risk(0),risk(F(1,4)))/L//1))
for v in (F(1),F(1,2),F(1,8),F(0)):
    A=8*v-1
    E=3+4*v*v
    assert E-A==4*(1-v)**2
    def poly(q):return 19*A*q*q+4*E*q-15*A
    if A>0:
        lo,hi=F(0),F(1)
        for _ in range(32):
            x=(lo+hi)/2
            if poly(x)>0:hi=x
            else:lo=x
        print('zero diagonal, visibility',v,'limit root bracket /100000',lo*100000//1,-(-hi*100000//1))
