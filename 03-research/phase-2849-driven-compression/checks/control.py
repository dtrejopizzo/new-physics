from fractions import Fraction as F
from math import factorial as fac,comb
S=10**22
p=F('3.1415926535897932384626433832795028841971')
def coefficients(j):
    t=[F(int(10**35*(-1)**k*(p*j/2)**(2*k)/fac(2*k)),10**35) for k in range(85)]
    m=[sum(a*F(2,2*k+i+1) for k,a in enumerate(t)) if i%2==0 else 0 for i in range(71)]
    m=[F(int(x*10**30),10**30) for x in m]
    return [int(S*p**n/fac(n)*sum(comb(n,i)*F(21,20)**(n-i)*m[i] for i in range(n+1))) for n in range(71)]
def df(n):
    return 1 if n<2 else n*df(n-2)
def overlap(n,c):
    return sum(F(c[k]*fac(k)*(-1)**((k-n)//2),S*df(k-n)*df(k+n+1)) for k in range(n,71,2))
def G(i,j):return F(int(i==j),2*i+1)
def A(i,j):
    if (i-j)%2==0:return G(i,j)/2
    return F([0,-1,0,1][(i-j)%4],i*(i+1)-j*(j+1))/p

u,v,w=map(coefficients,(1,3,9))
co=[[F(7*x+24*y,25) for x,y in zip(u,w)],v]
omega=F("11.8")
short=[[1034767914, 5216123511, 9738994753, 9755419231, 5998132677, 2579136886, 977359315, 437037248, 399938235, 343658127, -55695253, -257578284, 63429570, 243991124, -59181032, -218631812, 52781968, 187337078, -43568872, -151615812, 32499743, 112128269, -20026998, -68949097, 6245781, 22080262, 9053105, 28197133], [-4612245, 5096083155, 7940757033, -1464434141, -13500971945, -14243173377, -6631154153, -515870089, 1487190523, 833188319, -846208580, -986855033, 638289036, 937246061, -595193445, -869131773, 531888618, 761349411, -445129087, -627138168, 338359741, 474659426, -214659940, -307286980, 76283125, 126622813, 75141697, 65656616]]
raw=[]
for x in short:
    y=x+[0]*4
    for k in (0,1):
        i=len(x)+k
        t0=lambda j:(j+1)*(j+2)
        z=lambda j:(-1)**(j//2)*(2*j+3)
        h=sum(z(j)*x[j] for j in range(k,len(x),2))
        l=sum(z(j)*t0(j)*x[j] for j in range(k,len(x),2))
        y[i]=F(l-h*t0(i+2),z(i)*(t0(i+2)-t0(i)))
        y[i+2]=(-h-z(i)*y[i])/z(i+2)
    raw.append(y)
ij=[(0,0),(1,1),(0,1)]
def det(m):return m[0]*m[1]-m[2]**2
def check(raw,adjust):
    n=len(raw[0])
    B=[[F(t,10**10) for t in v] for v in raw]
    U=[[x+y for x,y in zip(v+[0,0],[0,0]+v)] for v in B]
    def compress(f):
        return [sum(x*y*f(i,j) for i,x in enumerate(U[k]) for j,y in enumerate(U[l])) for k,l in ij]
    g=compress(G);a=compress(A)
    m0=[]
    for i,k in ij:
        D0=sum(4*(2*j+3)*x*y for j,(x,y) in enumerate(zip(B[i],B[k])))
        C0=-2*sum(x*y for x,y in zip(B[i],U[k][1:]))
        m0.append((F(5,16)*F(7,2)**4-omega**2)*g[len(m0)]-2*omega*C0-D0)
    global trD
    assert min(g[:2])-abs(g[2])>F(1,10) and F(2)*fac(8)/600**8<F(1,10**12)
    trD=(F(5,16)*F(7,2)**4*sum(g[:2])-sum(m0[:2]))
    assert trD<100 and sum(g[:2])<F(156,100)**2 and max(g[:2])+abs(g[2])<2
    if adjust:
        factor=F(4,5)/(2*F(147,16)*F(49,4))
        g=[x*(1+F(1,10**9))-factor*y for x,y in zip(g,m0)]
    return g
from math import isqrt
def root(x):return F(isqrt(int(x*10**10))+1,100000)
def outer(v):
    a,b,c,d=v
    return a*a+b*b,c*c+d*d,a*c+b*d,b*c-a*d
def hull(raw,depth):
    m=len(raw[0])+1
    cols=[[x+y for x,y in zip(v+[0,0],[0,0]+v)] for v in raw]
    def coeff(v,r,k):
        return sum(v[n]*(-1)**((r-n)//2+n+j)*comb(n,j)**2*comb(m-n,k-j) for n in range(r,m+1,2) for j in range(max(0,k+n-m),min(n,k)+1))
    points=[tuple(F(coeff(v,r,k),10**10*comb(m,k)) for v in cols for r in range(2)) for k in range(m+1)]
    assert points[0]==points[1]==points[-1]==points[-2]==(0,0,0,0)
    assert not any(points[2]+points[-3])
    H=check(raw,True)+[F(0)]
    c=F(49,8)
    B=2*c
    cells=2**depth
    def split(P,l):
        if l:
            L=[];R=[]
            while P:
                L.append(P[0]);R.append(P[-1])
                P=[tuple((x+y)/2 for x,y in zip(u,v)) for u,v in zip(P,P[1:])]
            right=split(R[::-1],l-1)
            left=split(L,l-1)
            return tuple(map(max,zip(right,left)))
        for v in P:
            for i,x in enumerate(outer(v)):
                H[i]-=F(4,5)*x/(cells*(m+1))
        a,b,h,j=H
        det0=a*b-h*h-j*j
        assert a>0 and det0>0
        def sq(v):
            u,w,r,t=outer(v)
            return F(4,5)*(b*u+a*w-2*h*r-2*j*t)/det0
        top=max(map(sq,P))
        assert top<B,(float(top),float(B))
        deriv=[[m*cells*(y-x) for x,y in zip(u,v)] for u,v in zip(P,P[1:])]
        second=[[(m-1)*cells*(y-x) for x,y in zip(u,v)] for u,v in zip(deriv,deriv[1:])]
        vals=[]
        for i,row in enumerate(P):
            vals.append(sq([F(i,m)*x+F(m-i,m)*y-c*z for x,y,z in zip(deriv[i-1],deriv[min(i,m-1)],row)]))
        g2=max(vals)
        peak=g2/(B-top)
        Y=root(max(map(sq,second)))+c*root(max(map(sq,deriv)))+top*root(g2)/2
        slew=(Y**2+(root(top)*Y+B*peak)**2/(B-top)+B*top*g2/4)/B
        return top,peak,slew
    return split(points,depth)
top,peak,slew=hull(raw,6)
print('port squared, peak, slew upper thousandths',*[int(x*1000)+1 for x in (top,root(peak),root(slew))])
assert top<6 and peak<400 and slew<3514**2
N=16000
rho=F(5,24)*3514/N**2
duration=1+F(2,N)
varprice=2*(F(49,8)+20)*duration+F('3.5')*F('1.001')
assert duration<F('1.001')**2
quant=F(3,2**22)
assert 20+quant<21 and 3514+2*quant*N<3515
total=F('1.265')*(rho*varprice+duration*quant+F(30,10**6)+F('1.5')*F(50,10**6))
assert total<F('.000365')
assert 9*28*N==4032000
print('primitive trillionths upper',int(rho*10**12)+1)
print('post-loss HS billionths upper',int(total*10**9)+1)
