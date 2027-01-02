from math import isqrt
from fractions import Fraction as F
from math import factorial as fac,comb
short= [[-1142387, -5383950, -9848994, -9115043, -4140589, -1110782, -1701081, -1984635, -289785, 925527, 395725, -441443, -528860, -75542, 460854, 446231, -276668, -615847, 69006, 591579, 77295, -442112, -124210, 259252, 89701, -112499, -22809, 27812, -31849, 381], [225284, -5004114, -9543275, 468692, 17088882, 17591642, 1755153, -7862796, -2237498, 5081191, 3824722, -1328803, -3422062, -1366715, 2119337, 2748741, -658830, -2924786, -386475, 2339559, 801977, -1510493, -705764, 801669, 374989, -343971, -51765, 105667, -152099, -24717]]

raw=[]
for x in short:
    y=x[:]
    for k in (0,1):
        i=len(y)
        y.append(-sum(F((-1)**((i-j)//2)*(2*j+3)*x[j],2*i+3) for j in range(k,len(x),2)))
    assert all(sum((-1)**(j//2)*(2*j+3)*y[j] for j in range(k,len(y),2))==0 for k in (0,1))
    raw.append(y)
from math import lcm
S=10**150
def atan(q):
    return sum((-1)**j*(S//((2*j+1)*q**(2*j+1))) for j in range(130))
pi=16*atan(5)-4*atan(239)
assert 3*S<pi<4*S
def phase(k):
    a=-pi*k//16
    x,y=S,0
    t=S
    for j in range(1,221):
        t=t*a//(S*j)
        if j%2:y+=(-1)**(j//2)*t
        else:x+=(-1)**(j//2)*t
    return x,y
roots=[phase(k) for k in range(32)]
assert 7**221*10**150<fac(221)
assert 5**261>10**150
cols=[[x+y for x,y in zip(v+[0,0],[0,0]+v)] for v in raw]
def gram(x,y):return sum(F(a*b,10**14*(2*j+1)) for j,(a,b) in enumerate(zip(x,y)))
for x,y in (cols,cols[::-1]):
    assert abs(gram(x,x)-1)+abs(gram(x,y))<F(1,1000)
L=lcm(*(F(v).denominator for row in cols for v in row))*10**7
def derivatives(row):
    out=[]
    for r in range(34):
        a=b=0
        for j in range(r,34):
            t=int(F(row[j],10**7)*L)
            assert F(t,L)==F(row[j],10**7)
            t*=(-1)**((j+1)//2)*fac(j+r)//(fac(r)*fac(j-r))
            if j%2:b+=t
            else:a+=t
        assert abs(a)+abs(b)<L*10**65
        out.append(((-1)**r*a,(-1)**(r+1)*b,a,b))
    assert out[:2]==[(0,0,0,0)]*2
    return out[::-1]
der=list(map(derivatives,cols))
def lower(k):
    x,y=roots[k%32]
    inv=16*S*S//(pi*k)
    total=0
    for row in der:
        u=v=0
        for a,b,c,d in row:
            u,v=(v+b*S-c*y-d*x)*inv//S,-((u+a*S-c*x+d*y)*inv//S)
        total+=sum(max(0,abs(t)-L*10**110)**2 for t in (u,v))
    return total*800*10**24//(1001*32*(S*L)**2)
values=sorted((lower(k) for k in range(-16384,16385) if k),reverse=True)
# Fixed point dual certificate. Returned logarithms are lower bounds.
Q=10**12
def log_unit(a,b):
    assert b<=a<=2*b
    t=(a-b)*Q//(a+b)
    u=t
    total=0
    for j in range(12):
        total+=2*u//(2*j+1)
        u=u*t*t//(Q*Q)
    return total
ln2=log_unit(2,1)
def log_lower(a,b):
    s=0
    while 2*b<=a:
        b*=2
        s+=ln2
    return s+log_unit(a,b)
assert sum(isqrt(x)+1 for x in values)<21*Q
assert F(31,32)*21**2<2*392
for N,t in [(8000,15),(4000,20)]:
    tau=t*Q*Q//10000
    overlap=norm=penalty=0
    for val in values[:N]:
        x=isqrt(val)
        y=(x+isqrt(x*x+4*tau))//2
        overlap+=x*y
        norm+=y*y
        if y*y>tau:
            penalty+=(y*y-tau)*Q-tau*log_lower(y*y,tau)
    a=F(overlap,Q**2)
    d=F(isqrt(norm)+1,Q)
    c=F(penalty,Q**3)
    t=F(tau,Q**2)
    E=F(707,10**6)
    cost=(F(31,16)*(a-1-E*d)-c)/(32*t)
    peak=((a-1-(c+392*t)*F(16,31))/d-E)/F(1415,1000)
    print(N,'port squared floor millionths',int(cost*10**6),'dynamic floor millionths',int(peak*10**6))
    if N==8000:assert cost>F(133,10)
    if N==4000:assert peak>F(6,1000)
