"""Direction certificates for the bright grouping, integer arithmetic."""
from fractions import Fraction as F
from math import isqrt,factorial

def check(test):
    if not test:
        raise ArithmeticError('certificate failed')

Q=10**60
def atan(n):
    return sum(F((-1)**j,(2*j+1)*n**(2*j+1)) for j in range(52))
PI=int((16*atan(5)-4*atan(239))*Q)
LO=Q//20
HI=41*Q//20
KL=isqrt(LO*Q)
KH=isqrt(HI*Q)
def cis(x):
    x=(x+PI)%(2*PI)-PI
    a,b=Q,0
    for i in range(96,0,-1):
        a,b=Q-x*b//(i*Q),x*a//(i*Q)
    return a,b
def mul(z,w):
    x,y=z
    a,b=w
    return (x*a-y*b)//Q,(x*b+y*a)//Q
def times(z,t):
    return z[0]*t//Q,z[1]*t//Q
def rot(x,y,n):
    n%=4
    if n%2:
        x,y=-y,x
    return (-x,-y) if n>=2 else (x,y)
def weights(n):
    def weight(j):
        p=[F(1)]
        for k in range(n+1):
            if k!=j:
                p=[(a-k*b)/(j-k) for a,b in zip([0]+p,p+[0])]
        return sum(a*n**i/(i+1) for i,a in enumerate(p))
    w=[weight(j) for j in range(n+1)]
    check(sum(w)==1 and sum(map(abs,w))<10**7 and w==w[::-1])
    w[0]+=w[-1]
    return w[:-1]

# DFT with negative sign. Data scaled by Q throughout.
def fft(a,roots):
    n=len(a)
    stride=1
    while stride<n:
        for j in range(0,n,2*stride):
            for i in range(stride):
                x,y=a[i+j]
                u,v=mul(a[i+j+stride],roots[stride+i])
                a[i+j]=(x+u,y+v)
                a[i+j+stride]=(x-u,y-v)
        stride*=2

def fourier(space):
    # Centers k are even. s=2 pi (k+t)/(h-l), |t|<=1.
    n=4096 if space else 8192
    panels=n//32
    lo,hi=(KL,KH) if space else (LO,HI)
    width=hi-lo
    eps=1 if space else -1
    maxk=50 if space else 246
    centers=range(-maxk,maxk+1,2)
    records={k:[[] for j in range(3)] for k in centers}
    w=weights(32)
    roots=[None]*n
    stride=1
    while stride<n:
        for i in range(stride):
            roots[stride+i]=cis(-PI*i//stride)
        stride*=2
    rev=[int(format(j,'0%db'%(n.bit_length()-1))[::-1],2) for j in range(n)]
    factors=[]
    powers=[]
    vals=[[],[],[]]
    for j in range(n):
        v=lo+width*j//n
        u=v*v//Q if space else v
        amp=cis(PI*(u-105*Q//100)//(2*Q))[0]
        if space:
            amp=amp*isqrt(2*v*Q)//Q
        factors.append(eps*PI*(2*j-n)//n)
        powers.append((width*w[j%32]//panels)*amp//Q if j else 0)
        vals[0].append((Q,0))
        vals[1].append(cis(2*PI*u//Q))
        vals[2].append(cis(-32*isqrt(u*Q)))
    for m in range(33):
        for j in range(3):
            column=vals[j]
            b=[times(column[i],powers[i]) for i in rev]
            fft(b,roots)
            for k in centers:
                records[k][j].append(rot(*b[(-eps*k)%n],m))
        powers=[x*y//(Q*(m+1)) for x,y in zip(powers,factors)]
    return records

# Exp(i sum x_j t^j), constant and coefficients in fixed point.
def phase(x):
    z=[cis(x[0])]
    for n in range(1,33):
        a=b=0
        for j in range(1,min(n+1,len(x))):
            v,w=z[n-j]
            a-=j*x[j]*w
            b+=j*x[j]*v
        z.append((a//(Q*n),b//(Q*n)))
    return z
def spectral():
    w=(KH-KL)//48
    for j in range(24):
        y=KL+(2*j+1)*w
        yield j,[phase([0]),phase([2*PI*v//(Q*Q) for v in (y*y,2*y*w,w*w)]),phase([-32*y,-32*w])]

def root(y):
    z=[isqrt(Q*y)]
    for k in range(1,33):
        z.append(z[-1]*(3-2*k)*Q//(200*k*y))
    return z

def edge(space,high):
    # Power series in displacement t/100, always positive interior slope.
    y=(KH if high else KL) if space else (HI if high else LO)
    u=([y*y//Q,y//50,Q//10000] if space else [y,Q//100])
    v=[0]+[PI*a//(2*Q) for a in u[1:]]
    h=phase(v)
    flux=[x*isqrt(2*Q*Q)//Q for x in root(y)]
    env=[b for a,b in h]
    if space:
        env=[sum(env[j]*flux[k-j] for j in range(1,k+1))//Q for k in range(33)]
    scale=250 if space else 768
    arr=[]
    for ex in [[0],[2*PI*a//Q for a in u],[-32*a for a in ([y,Q//100] if space else root(y))]]:
        p=phase(ex)
        f=[]
        for k in range(1,33):
            a,b=[sum(env[j]*p[k-j][i] for j in range(1,k+1))//Q for i in range(2)]
            q=factorial(k)*100**k
            r=scale**(k-1)
            f.append(rot(a*q//r,b*q//r,(1 if space else -1)*(k-1)))
        arr.append(f)
    return arr

def form(row):
    n=len(row[0])
    out=[[0]*(2*n-1) for i in range(9)]
    cols=list(zip(*row))
    for i,((a,b),(c,d),(e,f)) in enumerate(cols):
        for j,((r,s),(t,u),(v,w)) in enumerate(cols):
            for p,q in zip(out,(a*r+b*s,c*t+d*u,e*v+f*w,2*(a*t+b*u),2*(b*t-a*u),
                                2*(a*v+b*w),2*(b*v-a*w),2*(c*v+d*w),2*(d*v-c*w))):
                p[i+j]+=q
    return out

def split(p,h):
    n=len(p)-1
    z=[x<<(n-i) for i,x in enumerate(p)]
    for i in range(n-1,-1,-1):
        for j in range(i,n):
            z[j]+=h*z[j+1]
    return z
def prove(p,d=0):
    if p[0]>sum(map(abs,p[1:])):
        return 1,d
    check(p[0]>0 and d<28)
    a,b=prove(split(p,-1),d+1)
    c,e=prove(split(p,1),d+1)
    return a+c,max(b,e)
def poly(M,H):
    return [sum(a*b for a,b in zip(H,v)) for v in zip(*M)]
def square(p):
    z=[0]*(2*len(p)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(p):
            z[i+j]+=x*y
    return z
def plus(a,b,n):
    return [[(x+u,y+v) for (x,y),(u,v) in zip(c,[rot(*k,n) for k in d])] for c,d in zip(a,b)]

def tail(space,Hs):
    a=edge(space,False)
    b=edge(space,True)
    A,B,C,D=map(form,(a,b,plus(a,b,0),plus(a,b,1)))
    count=depth=0
    norms=[sum(abs(x)+abs(y) for x,y in (p+q)) for p,q in zip(a,b)]
    check(sum(z*z for z in norms)<(20*Q)**2)
    for H in Hs:
        u=[x+y for x,y in zip(poly(A,H),poly(B,H))]
        v=[x-y for x,y in zip(poly(C,H),u)]
        w=[x-y for x,y in zip(poly(D,H),u)]
        u[0]-=Q**3//1000
        for p in [u,[x-y-z for x,y,z in zip(square(u),square(v),square(w))]]:
            a1,b1=prove(p)
            count+=a1
            depth=max(depth,b1)
    print("X-tail" if space else "T-tail",count,depth)

def interior(tag,gen,Hs):
    count=depth=0
    for m,row in gen:
        A=form(row)
        for j,H in enumerate(Hs):
            p=poly(A,H)
            p[0]-=Q**3//10**15
            try:a,b=prove(p)
            except ArithmeticError:
                print('failed',tag,m,j)
                raise
            count+=a
            depth=max(depth,b)
    print(tag,count,depth)

def matrices(table,cost):
    # qutrit Gram inverse, lower entries.
    a,b,c,d=map(F,'-0.00350208656277 0.00153567149660 -0.00076240288296 0.00056536657288'.split())
    g=a*a+b*b
    w=c*c+d*d
    P=[x/(1-g-w) for x in (1-w,1-g,1,c*a+d*b,d*a-c*b,-a,b,-c,d)]
    out=[]
    for line in table.splitlines():
        r,s,*row=line.split()
        check((int(r),int(s))==[(i,j) for i in (1,2,4,6,7) for j in (0,3,5,8,9)][len(out)])
        check(len(row)==9)
        H=[int((3*F(x)+(F(cost)-1)*y)*Q) for x,y in zip(row,P)]
        check(sum(x*x for x in H[:3])+2*sum(x*x for x in H[3:])<(40*Q)**2)
        out.append(H)
    return out


TABLE="""1 0 0.985108855400 -0.410887661328 0.420848251584 2.096814876257 -0.248343021402 -0.785068380182 1.150683175582 -3.710981887259 2.381273058020
1 3 1.105045069579 0.930691352548 -1.037697252485 2.044978867741 2.520912044848 0.673781818792 -0.635445226689 -0.927909726168 -2.930454928851
1 5 0.937566575350 -0.469729948318 0.505047969616 0.847734424294 -1.348619065382 -2.579725873417 -1.641434938154 -0.294790003126 -3.144552309618
1 8 1.048185336984 0.340197277636 -0.404524426512 -0.710710897340 1.658607851439 -0.629814741758 -2.821633290970 -3.633100520772 2.189283886424
1 9 -0.473902959580 1.359371518050 0.110282589824 0.348023874052 0.328612080007 -0.389805540539 -0.175874904461 -0.566815765899 -0.100934612756
2 0 1.052732063502 0.150725025988 -0.194066913062 -0.717784361751 -1.227959758952 0.750414422721 2.732740706136 -3.161145129230 0.496219817433
2 3 1.156657207381 1.274352416214 -1.416523758495 -1.318265868162 0.664786847265 2.156715784095 1.701476272551 -0.952917791547 -3.885044260986
2 5 1.012464571361 0.085604742650 -0.106918229361 -1.628923448224 -2.078507487879 -0.737103434652 0.444268210703 -0.440646624099 -3.872456415644
2 8 1.105511621875 0.767451190111 -0.871683494491 -3.057577349332 0.221861343493 0.946343649151 -0.309454595823 -3.073488833801 0.254593615139
2 9 -0.349173648653 1.426907822862 -0.077160870592 -0.487125612856 -0.044731536967 0.104766320932 0.454594071328 -0.599083981200 -0.568856977857
4 0 0.737483641965 -2.962385929637 3.237001977843 1.371936820084 -1.054060825591 1.069822217331 1.731568804514 -2.179870871461 2.310101296596
4 3 0.797323399879 -2.229530862278 2.452523838972 1.104172180175 1.755868021824 3.212892764781 -0.062994906301 1.324755668375 -3.549729410235
4 5 0.697047342011 -2.916273287670 3.206777902666 0.061937065152 -2.200837369477 -0.936422803755 -1.291009234074 1.422268084780 -3.619533028970
4 8 0.789275939268 -2.319273585023 2.531098288815 -1.714087007532 0.955775560622 1.361099902962 -2.528011210387 -1.993833189343 2.097631584606
4 9 -0.573058470076 0.693849687100 0.879666917655 0.111223428687 0.118832334827 0.129671404959 -0.043933955309 -0.078289064804 -0.173157060642
6 0 0.885756395118 -1.024554772697 1.142563852472 -0.015600992521 0.938955557919 -1.249668369611 2.433986687124 1.043389536664 3.052704501870
6 3 0.950312792442 -0.211701624190 0.268786878250 -0.436490201818 3.064270537657 -0.328801222866 1.436803351336 3.828616547486 -0.486220204829
6 5 0.853289444335 -1.050153611914 1.183843002084 -0.883404884839 0.083937406519 -2.572916051420 0.315657742071 3.447209970072 -1.084106246695
6 8 0.927090621896 -0.506992002160 0.575920645317 -2.146596982671 2.375357759005 -1.157737094627 -0.390732177516 1.311771996757 2.943339144157
6 9 -0.372446483514 0.974036933757 0.397202619963 -0.242314392537 0.698519526986 -0.592842811914 0.406984094420 0.836164422084 0.371854154116
7 0 0.975563771271 -0.317632761637 0.355547120501 1.506352104499 -2.100225983695 0.731197751398 1.402180435046 -0.242853548987 3.909341429463
7 3 1.101728325273 1.150469525997 -1.230296146474 1.282819503413 0.349104965922 2.729788274990 -0.445621268976 3.733475625556 -1.364047992338
7 5 0.925779816445 -0.383674357335 0.447178946623 0.212681375809 -3.183694835098 -1.227109597259 -1.555788662852 3.217244808284 -1.988107484457
7 8 1.041918162486 0.485980005114 -0.525123854926 -1.513297341127 -0.196144074457 0.994951167492 -2.799370167662 0.066054354073 3.805149210381
7 9 -0.500204532363 1.414077772251 0.087026531332 0.154902417590 -0.178872412055 0.039764556237 -0.127177700107 0.452024253260 0.285310938497"""


def errors():
    for n,r,width,panels in [(32,F('.04'),2,256),(32,F('.11'),F('1.21'),128)]:
        e=2*10**17*F(factorial(n),n**(n+1))*(width/(panels*r))**(n+1)
        check(e<F('4.5e-21'))
    check(F('1.415')*F('3.142')**33/factorial(33)<F('4.2e-21'))
    for s,r,b in [(768,F('.049'),74),(250,F('.15'),40)]:
        e=1000*s*s*factorial(33)/(r**33*(s-b)**34)
        check(e<F('9.4e-8'))

if __name__=='__main__':
    errors()
    Hs=matrices(TABLE,'10.99')
    check(len(Hs)==25)
    print("tests",len(Hs),"cost 10.99")
    print("domain leaves max_depth")
    for pos in (False,True):
        tail(pos,Hs)
    interior('E',spectral(),Hs)
    for pos in (True,False):
        records=fourier(pos)
        interior('X' if pos else 'T',records.items(),Hs)
    print('PASS')
