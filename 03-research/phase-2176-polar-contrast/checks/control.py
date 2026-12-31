from fractions import Fraction as F
N=40000
q=F(9702,10000)
R=F(15,100)
l=F(47,100)
u=1-l
def inv(n,p):return (1+3/(n*p))/(n*p)
def risk(e,m):
    n=N//2-m
    g=l/(1-u*e)
    c=(F(625,1000)*g+F(70,100))/2
    disc=min(2*x*(1-x) for x in (l*e,u))
    a=disc*q*q
    ang=(F(85,100)*inv(m,a)/c**2+((F(70,100)/c-1)/5)**2)*F(25,96)
    v0=F(35,100)+F(14,15)*2*g*(1-g)
    v1=F(35,100)
    vm=F(35,100)+F(14,15)
    out=[]
    for x in (l*e,u):
      for y in (l*e,u):
        p0,p1,pm=[q*q*f for f in ((1-x)*(1-y),x*y,x+y-2*x*y)]
        V0,V1,Vm=inv(n,p0)*v0,inv(n,p1)*v1,inv(n,pm)*vm
        z=F(38,100)**2*V0+F(41,100)**2*V1+F(21,100)**2*Vm
        rad=(1+g*F(995,1000))/2
        bias=((1-rad)/rad)**2+ang/rad
        bad=(1-a)**200+sum((1-p)**200 for p in (p0,p1,pm))
        out.append(N*(z+(V0+V1)/(2*rad**2)+R**2*(bias+4*bad)))
    return max(out)
for e in (950,970,980,990,995,1000):
    print(e,[int(risk(F(e,1000),m)*10**5)+1 for m in (1000,1500,2000,2500,3000)])
assert risk(F(95,100),2000)<F(69351,10000)
assert risk(F(98,100),2000)<F(57379,10000)
