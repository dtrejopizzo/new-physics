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
gap2=(r(4)-r(0))**2+4*b*b*24
slope2=4*b*b*24*((1-q)*(1-q**4)/3)**2*(1-gap2/2)**2
assert gap2<1
kick=F(12,37)**2*12
loss=2*(18*K/slope2+kick)/D
radial=F(5,2)/J
print('slope squared lower',slope2)
print('absolute loss ceilings in single-copy units',int(loss)+1,int(radial)+1)
assert loss<282000000 and radial<48
assert F(20000,10**9)+2*F(3648,20000)+2*F(282,1000)*(1+F(3648,200000))<1
