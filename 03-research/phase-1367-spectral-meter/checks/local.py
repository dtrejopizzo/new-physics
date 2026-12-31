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
p0=(1-q)/3
p2=p0*q**2
p4=p2*q**2
gap=(p0-p2)*(p2-p4)
c=F(12,37)
assert 12*c*c<4
assert gap*c*F(7,5)*F(7,8)>F(1,3000)
assert J0>F(1,20) and (J-J0)/J0<F(1,100)
pilot=32**2*(a*a-4)**5/6
M4=2*geom(lambda n:(n+5)**4)
M6=2*geom(lambda n:(n+5)**6)
R=512*M6*(2*3000**2+F(1,4))+8192*M4**2*(28*3000**4+F(3,16))
print('angle slope lower',gap*c*F(7,5)*F(7,8))
print('pilot variance ceiling',int(pilot)+1,'half cost ceiling',int(R)+1)
n=10**31
m=10**6
frac=F(m+20000,4*n)
signed=frac+F(3648,20000)+F(10*64,16*n*D)*(1+F(3648,20000))
radial=frac+2*R/(n*J0)+2*pilot*(J-J0)/(m*J0)
assert signed<1 and radial<1
print('loss coefficients ppm',int(signed*10**6)+1,int(radial*10**6)+1)
