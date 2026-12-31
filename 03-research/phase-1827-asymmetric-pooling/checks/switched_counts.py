from fractions import Fraction as F
from itertools import product
u=F(2,5)
j=u*u
def dist(v,t,x,y,mix=True):
    # order mixed flags such that site two is negative. y scaled by sqrt(2) on mixed.
    A=1+v*x
    B=1+t*x
    C=1-v*x
    D=1-t*x
    s=u*(A+B)/2
    c=u*C
    r=u*D
    sc=j*C*B/2
    sr=j*A*D/2
    cr=j*C*D
    null=1-s-c-r+sc+sr+cr
    s,c,r=s-sc-sr,c-sc-cr,r-sr-cr
    if not mix:
        return [null,s,c,r,sc,sr,cr]
    if v==t:
        plus=c+j*v*t*y*y/2
        minus=c-j*v*t*y*y/2
        pm=sc+j*v*t*y*y/2
        sp=sc-j*v*t*y*y/2
        return [null,minus,sp]+[(s+plus)/2+i*(u-j*D)*v*y for i in (-1,1)]+[(pm+cr)/2+i*j*v*D*y for i in (-1,1)]
    return [null,c,sr]+[(s+r)/2+i*(u-j*C)*t*y for i in (-1,1)]+[(sc+cr)/2-i*j*t*C*y for i in (-1,1)]
T=Q=F(0)
for v,t,p in [(1,1,u*u),(F(-2,3),F(-2,3),(1-u)**2),(1,F(-2,3),2*u*(1-u))]:
    v,t=F(v),F(t)
    for mix in (False,True):
        f=lambda x,y:dist(v,t,F(x),F(y),mix)
        a=f(0,0)
        b,c,d,e=f(1,0),f(-1,0),f(0,1),f(0,-1)
        k=1 if v==t else 2
        info=quad=F(0)
        for h,l,m,n,o in zip(a,b,c,d,e):
            weight=((l-m)**2+(n-o)**2/k)/(4*h*h)
            info+=weight*h
            quad+=weight*((l+m-2*h)+(n+o-2*h)/k)/4
        print(v,t,mix,info,quad)
        if mix:
            T+=p*info
            Q+=p*quad
print('trace and radial correction',T,Q)
assert T==F(30002,28125) and Q==F(34388,253125)
# Independent wedge push. On mixed leaves y denotes physical y/sqrt(2).
# Use unnormalized integer rows on four inputs [A,C,B,D].
def direct(v,t,x,y):
    equal=v==t
    if equal:
        rows=[[1,1,1,1],[1,-1,1,-1],[0,1,0,-1]]
        norms=[4,4,2]
    else:
        # s +/- r normalized, represented below by evaluating one- and
        # two-body terms with polynomial arithmetic in sqrt(2).
        rows=[[1,0,1,1],[1,0,1,-1],[0,1,0,0]]
        norms=[4,4,1]
    class R:
        def __init__(self,a,b=0):
            self.a,self.b=F(a),F(b)
        def __add__(self,z):
            return R(self.a+z.a,self.b+z.b)
        def __sub__(self,z):
            return R(self.a-z.a,self.b-z.b)
        def __mul__(self,z):
            return R(self.a*z.a+2*self.b*z.b,self.a*z.b+self.b*z.a)
        def real(self):
            assert self.b==0
            return self.a
    rows=[[R(0,k) if not equal and col==3 else R(k)
           for col,k in enumerate(row)] for row in rows]
    def local(g):
        z=R(g*y) if equal else R(0,g*y)
        return [[R(1+g*x),z],[z,R(1-g*x)]]
    a,b=local(v),local(t)
    def one(row,n):
        return u*sum(((row[i]*row[k]*a[i][k]+row[2+i]*row[2+k]*b[i][k])
                      for i,k in product(range(2),repeat=2)),R(0)).real()/n
    def pair(i,k):
        r,s=rows[i],rows[k]
        f={(l,h):r[l]*s[2+h]-r[2+h]*s[l] for l,h in product(range(2),repeat=2)}
        return j*sum((f[l,h]*f[g,o]*a[l][g]*b[h][o]
                      for l,h,g,o in product(range(2),repeat=4)),R(0)).real()/(norms[i]*norms[k])
    p,m,d=[one(r,n) for r,n in zip(rows,norms)]
    z,w,l=pair(0,1),pair(0,2),pair(1,2)
    result=[1-p-m-d+z+w+l,d-w-l,z,m-z-l,p-z-w]
    return result+([l,w] if equal else [w,l])
for v,t in ((1,1),(F(-2,3),F(-2,3)),(1,F(-2,3))):
    for x,y in ((0,0),(1,0),(-1,0),(0,1),(0,-1),(1,1)):
        args=tuple(map(F,(v,t,x,y)))
        assert direct(*args)==dist(*args),(args,direct(*args),dist(*args))
print('all degree-two wedge likelihoods agree')
# Stable scores fixed at nominal efficiency. Interpolate polynomials on a
# calibration interval in a unit coordinate, and enclose by coefficient sums.
def tables(eff):
    global u,j
    u=eff/2
    j=u*u
    ans=[]
    for v,t,p in [(1,1,j),(-u/(1-u),-u/(1-u),(1-u)**2),(1,-u/(1-u),2*u*(1-u))]:
        def sample(x,y):
            return dist(v,t,F(x),F(y))
        k=1 if v==t else 2
        for h,l,m,n,o in zip(sample(0,0),sample(1,0),sample(-1,0),sample(0,1),sample(0,-1)):
            ans.append((p*h,p*(l-m)/2,p*(n-o)/2,p*((l+m-2*h)+(n+o-2*h)/k)/4,k))
    return ans
center=F(4,5)
base=tables(center)
def moments(e):
    a=b=c=F(0)
    for (h,x,y,_,k),(p,l,r,q,_) in zip(base,tables(e)):
        w=(x*x+y*y/k)/h**2
        a+=w*p
        b+=w*q
        c+=(x*l+y*r/k)/h
    return a,b,c
assert moments(center)==(T,Q,T)
width=F(1,10000)
data=[moments(center+width*i) for i in range(5)]
def dev(vals):
    out=[F(0)]*5
    p=[F(1)]
    for k in range(5):
        for i,c in enumerate(p):
            out[i]+=c*vals[0]
        vals=[b-a for a,b in zip(vals,vals[1:])]
        p=[(x-k*y)/(k+1) for x,y in zip([0]+p,p+[0])]
    return sum(abs(z) for z in out[1:])
a,b,c=map(dev,zip(*data))
N=50000
risk0=4*(T+a)/T**2
radial=4*(Q+b)/T**2-(1-c/T)**2+N*(c/T)**2
print('risk constant cap',risk0,'radial coefficient negative',radial<0)
assert radial<0 and risk0<F(3751,1000)
# Independent upper information trace for radius 1/5 and prior boundary.
ka=F(4,9)
third=F(4,25)**3*(1/F(4,25)**2-2/F(6,25)**2+1/F(9,25)**2)
r=F(1,5)
two=ka+abs(third)*r+ka*r*r/(1-r)
three=F(8,15)/(1-r*r)
four=F(16,25)/(1-r*r)
cap=max(three+two,2*two,four)
prior=F(7,50)
assert 2*prior**2<r*r
low=4/(cap+20/(N*prior**2))
assert low>F(19,5)
print('rank 2,3,4 caps',two,three,four,'independent risk constant floor',low)
assert three>=two and four<three+two
mean_cap=ka+F(8,15)+abs(third)*r/2+(ka/(1-r)+F(8,15)/(1-r*r))*r*r/4
disk_low=4/(mean_cap+24/(N*r*r))
print('disk prior risk constant floor',disk_low)
assert disk_low>F(397,100)
