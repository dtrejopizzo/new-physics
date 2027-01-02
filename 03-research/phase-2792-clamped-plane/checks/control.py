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
short= [[-1142387, -5383950, -9848994, -9115043, -4140589, -1110782, -1701081, -1984635, -289785, 925527, 395725, -441443, -528860, -75542, 460854, 446231, -276668, -615847, 69006, 591579, 77295, -442112, -124210, 259252, 89701, -112499, -22809, 27812, -31849, 381], [225284, -5004114, -9543275, 468692, 17088882, 17591642, 1755153, -7862796, -2237498, 5081191, 3824722, -1328803, -3422062, -1366715, 2119337, 2748741, -658830, -2924786, -386475, 2339559, 801977, -1510493, -705764, 801669, 374989, -343971, -51765, 105667, -152099, -24717]]

raw=[]
for x in short:
    y=x[:]
    for k in (0,1):
        i=len(y)
        y.append(-sum(F((-1)**((i-j)//2)*(2*j+3)*x[j],2*i+3) for j in range(k,len(x),2)))
    assert all(sum((-1)**(j//2)*(2*j+3)*y[j] for j in range(k,len(y),2))==0 for k in (0,1))
    raw.append(y)
ij=[(0,0),(1,1),(0,1)]
def det(m):return m[0]*m[1]-m[2]**2
def check(raw):
    n=len(raw[0])
    B=[[F(t,10**7) for t in v] for v in raw]
    U=[[x+y for x,y in zip(v+[0,0],[0,0]+v)] for v in B]
    def compress(f):
        return [sum(x*y*f(i,j) for i,x in enumerate(U[k]) for j,y in enumerate(U[l])) for k,l in ij]
    g=compress(G);a=compress(A)
    W=[[sum(x*overlap(i,b) for i,x in enumerate(v)) for b in co] for v in U]
    m=[F(4,5)*(z+sum(x*y for x,y in zip(W[i],W[j]))/2) for z,(i,j) in zip(a,ij)]
    d=(W[0][0]*W[1][1]-W[0][1]*W[1][0])**2/det(g)
    one=(m[0]*g[1]+m[1]*g[0]-2*m[2]*g[2]-2*det(m))/det(g)+F(8,25)*d
    lo=min(g[:2])-abs(g[2])
    assert lo>F(999,1000) and max(map(abs,g))<2 and max(map(abs,a))<2 and max(abs(x) for row in W for x in row)<2 and all(sum(map(abs,v))<100 for v in U)
    print(n,'ppm d2 one info',*[int(t*10**6) for t in (d,one,F(16,25)*d/one)],'gram',int(lo*1000),'peak2',int(sum(sum(map(abs,v))**2 for v in U)/lo)+1,'slew2',int(sum(sum(abs(x)*(4*i+6) for i,x in enumerate(v))**2 for v in B)/lo)+1)
    return d,one
d,one=check(raw)
def hull(raw,depth):
    m=len(raw[0])+1
    cols=[[x+y for x,y in zip(v+[0,0],[0,0]+v)] for v in raw]
    def coeff(v,r,k):
        return sum(v[n]*(-1)**((r-n)//2+n+j)*comb(n,j)**2*comb(m-n,k-j) for n in range(r,m+1,2) for j in range(max(0,k+n-m),min(n,k)+1))
    points=[tuple(F(coeff(v,r,k),10**7*comb(m,k)) for v in cols for r in range(2)) for k in range(m+1)]
    assert points[0]==points[1]==points[-1]==points[-2]==(0,0,0,0)
    eta=F(4,5)
    f=eta/(1-eta)*F(1000,999)
    c=F(49,8)
    def sq(row):return sum(x*x for x in row)
    maxima=[F(0)]*3
    def split(P,l):
        if not l:
            top=max(map(sq,P))*f
            assert top<2*c
            deriv=[[m*2**depth*(y-x) for x,y in zip(u,v)] for u,v in zip(P,P[1:])]
            second=[[2**depth*(m-1)*(y-x) for x,y in zip(a,b)] for a,b in zip(deriv,deriv[1:])]
            for index,rows in enumerate((P,deriv,second)):
                maxima[index]=max(maxima[index],f*max(map(sq,rows)))
            vals=[]
            for i,row in enumerate(P):
                vals.append(sq([F(i,m)*x+F(m-i,m)*y-c*z for x,y,z in zip(deriv[i-1],deriv[min(i,m-1)],row)]))
            return max(vals)*f/(2*c-top)
        L=[];R=[]
        while P:
            L.append(P[0]);R.append(P[-1])
            P=[tuple((x+y)/2 for x,y in zip(u,v)) for u,v in zip(P,P[1:])]
        return max(split(L,l-1),split(R[::-1],l-1))
    result=split(points,depth)
    assert all(a<b*b for a,b in zip(maxima,(3,181,65300)))
    print("scaled derivative squares ceilings",*[int(x)+1 for x in maxima])
    return result
h2=hull(raw,5)
print('peak squared ceiling',int(h2)+1)
assert 8*F(7**71,fac(71))+4*3**7*(F(15**170,fac(170))+F(85,10**35)+F(5,10**39))+2*3**7*F(1,10**30)+F(71,10**22)+F(30*3**7,10**39)<F(1,10**19)
t=F(1,100)
E=1/sum(5**j*F(1,fac(j)) for j in range(40))
w=288*t**3*E
r=4*(12*t*t*E+2*w)
cost=F(4,5)*(F(88,7)*t*t/F(244,100)+r/2)
D=F(7373,100000)
assert D*D+F(1,10**9)<d
V=one+F(1,10**9)+cost
slope=(1-w)*F(16,25)*(D-r)
x=F(35,80)
risk=V*(F(1,39600)+(1+x+x*x)/50400)/slope**2
print('risk upper billionths',int(risk*10**9)+1)
assert h2<90**2 and risk<F(20031,10**7)
b=F(7,2)
u=F(18,10)
c=b*b/2
assert b*b-9>u*u
assert 181+F(27,2)<195
assert 3*195/u<=325
assert 65300+c*181+F(9,2)*315<68000
assert (195*315+3*68000+325*315)/u<205000
assert 195**2+325**2<(110*b)**2
assert 68000**2+205000**2<(63000*b)**2
assert 3*(63000+90*110)+2*(90+4)*90<236000
print('peak <90, slew <236000 in normalized time')
