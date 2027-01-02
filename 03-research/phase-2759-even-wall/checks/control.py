"""Weighted polygonal kernel certificate. Fixed point integer Schur lower bounds."""
from decimal import Decimal as D, getcontext
getcontext().prec=65
pi=D('3.1415926535897932384626433832795028841971693993751')
def at(n):return sum(D(-1)**i/(2*i+1)/D(n)**(2*i+1) for i in range(42))
assert abs(16*at(5)-4*at(239)-pi)<D('1e-48')
def cos(x):
    assert abs(x)<5
    t=s=D(1)
    for i in range(1,41):
        t=-t*x*x/((2*i-1)*2*i);s+=t
    return s
def ch(x):
    z=x.exp()
    return (z+1/z)/2
def w(x):
    y=1-2/(1+x.exp())
    # sinc(y+1.5)+sinc(y-1.5)
    return 3*cos(pi*y)/(pi*(D('2.25')-y*y))*cos(pi*y*21/20)/ch(x/2)
def kernel(x):
    if not x:return 1/pi**2
    z=(x/2).exp()
    return x/(pi*pi*(z-1/z))
n=200
mesh=D(1)/4
K=[1/(2*pi*ch(D(i)/32)) for i in range(2401)]
W=[w(D(i)/16)/16 for i in range(1601)]
g=[sum(W[abs(i)]*K[abs(4*j-i)] for i in range(-1600,1601)) for j in range(n+1)]
T=[kernel(mesh*i) for i in range(2*n+1)]
S=10**20
def check(a,b,even):
    # W(u)>=a+b(cosh u-1). Inner form pays .008 interpolation and tail.
    assert b*(ch(D(50))-1)>10**6
    M=[]
    for i in range(0 if even else 1,n+1):
        row=[]
        for j in range(0 if even else 1,i+1):
            v=-T[i-j]+(-T[i+j]+g[i]*g[j] if even else T[i+j])
            if i==j:
                cost=a-D('.008')+b*(ch(mesh*max(0,i-1))-1)
                v+=cost*(2 if i==0 else 1)/mesh-D('1e-8')
            row.append(int(S*v))
        M.append(row)
    size=len(M)
    for k in range(size):
        p=M[k][k]
        if p<=0:raise ArithmeticError((a,b,even,k))
        for i in range(k+1,size):
            row=M[i];z=row[k]
            for j in range(k+1,i+1):
                row[j]-=z*M[j][k]//p
            row[i]-=size
    return size
for a,b,rho in [('.845','3e-8','.865928'),('.948','4e-14','.9522')]:
    a,b,rho=map(D,(a,b,rho))
    print(a,b,check(a,b,True),check(a,b,False),int((rho-a)/(D('9.87')*b)))
for a,b,budget in [('.63','.003',1),('.72','.0002',10),('.78','.00001',100),('.81','.000001',1000)]:
    a,b=map(D,(a,b))
    check(a,b,True);check(a,b,False)
    rho=a+b*D('9.87')*budget
    L=D('.96461')*(1-D('.20891'))+D('.81769')*(D('.43155')-D('.6'))
    p=D('.66873422')+D('.3024')/4*((L**2+4*D('.81769')**2*D('.8')**2*D('.059352')*rho).sqrt()-L)
    print(budget,rho,'success below millionths',int(p*10**6)+1)
    assert p<D('.67353')
def lower(p):
    n=100000;m=(n+1)*p//1000000
    mass=[0]*(n+1);total=0
    for step in [-1,1]:
        a=b=10**32
        for i in range(m,n+1 if step==1 else -1,step):
            if i!=m or step==1:mass[i]=a;total+=b
            if step==1:num,den=(n-i)*p,(i+1)*(1000000-p)
            else:num,den=i*(1000000-p),(n-i+1)*p
            a=a*num//den;b=(b*num+den-1)//den
    return [v*10**20//total for v in mass]
overlap=sum(map(min,lower(668734),lower(673530)))
print('testing overlap lower in 1e-20 units',overlap)
assert overlap>10**19
