from fractions import Fraction as F
a=F(7,2)
s=a-1
q=s/a
def r(n):return 2/a**2-4*n/(s*a**2)+n*(n-1)/(s*s*a*a)
def geom(f):
    row=[f(i) for i in range(8)]
    ans=0
    for k in range(7):
        ans+=row[0]*s**k
        row=[v-u for u,v in zip(row,row[1:])]
    assert row==[0]
    return ans
b=3/(32*a**4*(1+q**4))
def C(h):
    A=h*(h-1)
    B=(h-2)*(h-3)
    return 4*F(12,37)**2*((r(h)-r(h-2))**2*A+(r(h-2)-r(h-4))**2*B+b*b*A*B*(A+B))
K=(geom(lambda n:C(n+4))+sum((1-q)*q**n*C(n+2) for n in range(2)))/3
J=geom(lambda n:r(n)**2)+(1+q**4)*b*b*geom(lambda n:(n+4)*(n+3)*(n+2)*(n+1))/3
D=F(48,37)
J0=geom(lambda n:r(n)**2)
assert J0>F(1,20) and (J-J0)/J0<F(1,4)
assert 4*F(12,37)**2*12<6
assert 2*F(12,37)**2*((1-q)*(1-q*q)/3)**2>F(1,50)**2
assert F(1,50)-F(6,1024)>F(1,100)
M4=geom(lambda n:(n+5)**4)
M6=geom(lambda n:(n+5)**6)
R=8*M6*(20000+F(1,4))+32*M4**2*(28*10**8+F(3,16))
print('moments',M4,M6,'half cost ceiling',int(R)+1)
print('corner relative ppm',int(10**6*(J-J0)/J0)+1)
assert R<10**19
k=10
pilot=F(20000,2*10**23)
assert pilot+4*R/(10**23*J0)+2*(J-J0)/J0<1
assert pilot+F(3648,20000)+F(10*1024**2,8*10**23)*(1+F(3648,20000*k))/D<1
