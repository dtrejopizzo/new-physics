from math import isqrt,comb
from fractions import Fraction as F
S=1<<96
L=256
# cos and sin at one grid step
a=0
for _ in range(6):
    a=isqrt(S*(S+a)//2)
b=isqrt(S*S-a*a)
C=[S]
y=0
for _ in range(64):
    x=C[-1]
    C.append((x*a-y*b)//S)
    y=(y*a+x*b)//S
C[64]=0
C=C+[-x for x in C[-2:0:-1]]
C=C+[-x for x in C]
assert len(C)==256 and all(C[i]==C[-i] for i in range(L))
def angle(x,y):
    if y<0:return -angle(x,-y)%L
    return max(range(129),key=lambda j:x*C[j]+y*C[j-64])
# A packed bivariate probability polynomial, denominator S per lane.
B=224
def kernel(schedule,eta):
    m=schedule.count("X")*2
    assert m==2*schedule.count("Y")
    side=m//2+1
    D=side**2
    mask=(S-1)*((1<<(B*D))-1)//((1<<B)-1)
    t=[S*z//9000 for z in (8999,1,9,8991)]
    def scale(x,p):
        return (x*p>>96)&mask
    directions=[angle(2*(j%side)-m//2,2*(j//side)-m//2) for j in range(D)]
    radii=[(2*(j%side)-m//2)**2+(2*(j//side)-m//2)**2 for j in range(D)]
    out={}
    for i in range(129):
        for start in range(2):
            u,v=(S,0) if start==0 else (0,S)
            for axis in schedule:
                if axis=="-":
                    u,v=scale(u,t[0])+scale(v,t[2]),scale(u,t[1])+scale(v,t[3])
                    continue
                h=B*(side if axis=="Y" else 1)
                p=(C[i-64] if axis=="Y" else C[i])*eta//100
                low=(S-p)//2-10**8
                high=(S+p)//2-10**8
                f=scale(u,t[0])+scale(v,t[2])
                g=scale(u,t[1])+scale(v,t[3])
                r=scale(f,S//2)
                u=r+(r<<h)
                v=scale(g,max(0,low))+(scale(g,max(0,high))<<h)
            for end,z in enumerate((u,v)):
                raw=z.to_bytes(D*28,'little')
                for j in range(D):
                    mass=int.from_bytes(raw[28*j:28*j+28],'little')
                    r=radii[j]
                    if r not in out:out[r]=[[0]*L for _ in range(4)]
                    row=out[r][2*start+end]
                    k=(directions[j]-i)%L
                    row[k]+=mass
                    if i not in (0,128):row[-k%L]+=mass
    for start in (0,2):
        total=sum(sum(rows[start])+sum(rows[start+1]) for rows in out.values())
        assert 0<=S*L-total<=S*L//10**15
    return out
def mul(A,B):
    a,b,c,d=A
    e,f,g,h=B
    return ((a*e+b*g)//S,(a*f+b*h)//S,(c*e+d*g)//S,(c*f+d*h)//S)
def add(A,B):return tuple(a+b for a,b in zip(A,B))
def step(n):
    v=F(899,900)**n
    return tuple(int(S*x) for x in ((9+v)/10,(1-v)/10,9*(1-v)/10,(1+9*v)/10))
O=(0,)*4
I=(S,0,0,S)
FJ=[92-abs(j) for j in range(-91,92)]
def damp(k):
    return F(sum(x*y for x,y in zip(FJ,FJ[k:])),sum(x*x for x in FJ))
def calc(schedule,data,r2,blocks):
    m=2*schedule.count("X")
    bins=[[0]*L for _ in range(4)]
    z=[0]*4
    for r,rows in data.items():
        for j,row in enumerate(rows):
            if r<r2:z[j]+=sum(row)
            else:bins[j]=[x+y for x,y in zip(bins[j],row)]
    z=tuple(x//L for x in z)
    assert all(row[i]==row[-i] for row in bins for i in range(L))
    def moment(k):
        a=tuple(sum(x*C[i*k%L] for i,x in enumerate(row))//(L*S) for row in bins)
        Z=step(12)
        A=O
        for i in range(288//len(schedule)):
            A=add(mul(A,step(len(schedule))),mul(Z,a))
            Z=mul(Z,z)
        u,v,r,w=I,O,O,O
        T=step(300)
        for j in range(blocks):
            if j%2:
                v,r=r,v
            u,v,r,w=mul(u,Z),add(mul(u,A),mul(v,T)),mul(r,Z),add(w,mul(r,A))
            if j%2:
                v,r=r,v
        return F(9*(w[0]+w[1])+w[2]+w[3],10*S)
    coeff=[F(0)]+[moment(k)*damp(k)**2 for k in range(1,m+1)]
    assert all(abs(a)<=1 for a in coeff)
    def tail(j):
        series=sum(coeff[k]*F(C[(j*k-64)%256],k*S) for k in range(1,m+1))
        return 1-F(j,128)-2*series/pi
    return [(1-moment(0))/2,1-coeff[1]]+[tail(j) for j in (8,16,32,64)]

def atan_bounds(q):
    t=sum(F((-1)**i,(2*i+1)*q**(2*i+1)) for i in range(18))
    return t,t+F(1,37*q**37)
a,b=atan_bounds(5)
c,d=atan_bounds(239)
pi=F(3141592653589793238,10**18)
assert pi<16*a-4*d<16*b-4*c<pi+F(1,10**18)
assert a>0

def expneg(t):
    term=total=F(1)
    for j in range(1,81):
        term=term*t/j
        total+=term
    return 1/total
w=F(22,7*32)
wlo=F(31415,320000)
assert wlo<pi/32
pmin,pmax=F(38,10),F(42,10)
gmin,gmax=F(95,100),F(105,100)
D=1+(w*pmax)**2
eps=F(25,10000)
assert D<F(1083,1000)**2
assert gmin*gmin>F(87,100)**2*D
assert 4*gmax*expneg(60/pmax)<eps-F(249,100000)
assert eps*F(1083,1000)/(wlo*(gmin/D-eps))<F(35,1000)
assert eps/(F(87,100)*(F(87,100)-eps))*gmax<F(36,10000)
assert 1-F(22,7*16)**2/2>F(98,100)
pilot=32*expneg(192*(F(98,100)*F(249,100000))**2/(4*F(3,1000)**2))
assert (100000-64)//300==333
def bound(gap,runs,trained):
    if trained:
        err,gain,noise,pole,blocks=F(35,1000),F(36,10000),F(3,1000),F(4235,1000),332
        qmin=F(94,100)
    else:
        err,gain,noise,pole,blocks=F(25,1000),F(2,1000),F(6,1000),4,333
        qmin=F(1)
    margin=F(1,2)-34*gain-(1+gain)*err*2*(1+1/pmin)
    energy=34+2*gap+pole**2*F(22,7)**2/(4*gap)
    assert margin>0
    return (pilot if trained else 0)+2*blocks*4*runs*2*expneg((margin*qmin)**2/(2*energy*noise**2))
# Positive-band whole train and capture
eps=F(1,3)**32
res=F(1,10**15)
assert F(2**32,comb(32,16))<8
assert 8*(F(22,70)**32)/res<19**2
assert 8*(16*F(22,7))**2*F(22,70)**30/res<3040**2
assert 330<19**2 and 3040+F(19**3,2)<6500
assert 6500+50*F(22,7)*19<9500
transfer=2*333*272*(eps+res)/(1-eps-res)
assert transfer<F(3,10**10)
print("transfer upper units 1e-15",transfer*10**15//1+1)
def clock_floor(n):
    # Full active blocks for the stronger competitor
    R=10**30
    def power(x,k,up):
        def rnd(x):
            return F(-(-x*R//1) if up else x*R//1,R)
        a=F(1)
        x=rnd(x)
        while k:
            if k%2:a=rnd(a*x)
            x=rnd(x*x)
            k//=2
        return a
    x=F(8999,9000)
    def f(t):
        return F(9,10)+F(899,900)**t/10
    product=power(x,287*n,False)*power(f(313),n-2,False)
    root=F(isqrt(product.numerator*R**2//product.denominator),R)
    both=power(x,287*n,True)*power(f(13),n-1,True)
    return F(9,10)*(root-both/2)
floor=clock_floor(333)
print("fixed schedule floor units 1e-15",floor*10**15//1)
for schedule,cut,gap,runs in [("--"+"X"*34+"--"+"Y"*34,1006,2,2),
                               ("--"+"X"*17+"-"+"Y"*34+"-"+"X"*17,982,1,3)]:
    assert len(schedule)==72
    data=kernel(schedule,97)
    for trained in (False,True):
        blocks=332 if trained else 333
        risks=calc(schedule,data,cut,blocks)
        failure=bound(gap,runs,trained)
        print('runs blocks',runs,blocks,'fault upper units 1e-12',failure*10**12//1+1)
        for label,v in zip(('half fallback','cosine loss','11.25','22.5','45','90'),risks):
            radius=F(1,10**9)+(2 if label=='cosine loss' else 1)*(failure+transfer)
            print(label,'endpoints units 1e-10',(v-radius)*10**10//1,(v+radius)*10**10//1+1)
        assert risks[-1]+radius<5*floor
        assert risks[-1]-radius>4*F(18929,10**9)
