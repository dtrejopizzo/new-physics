"""Normalized ten-report assignment. Certified Fourier quadrature from phase 033."""
from fractions import Fraction as F
from math import factorial, isqrt


def check(v):
    if not v:
        raise ArithmeticError("ten-label check failed")


Q = 10**32
PI = 314159265358979323846264338327950


def atan_recip(n):
    r = sum(F((-1)**k, (2*k+1)*n**(2*k+1)) for k in range(26))
    return r, r+F(1, 53*n**53)


a, b = atan_recip(5)
c, d = atan_recip(239)
check(PI-1 < Q*(16*a-4*d) < Q*(16*b-4*c) < PI+1)


def sq(x):
    return isqrt(x*Q)


def cis(x):
    # Reduce to [-pi,pi] then alternate real and imaginary terms.
    x = (x+PI) % (2*PI)-PI
    t = r = Q
    s = 0
    for k in range(1, 57):
        t = t*x//(Q*k)
        if k % 4 == 0:
            r += t
        elif k % 4 == 1:
            s += t
        elif k % 4 == 2:
            r -= t
        else:
            s -= t
    return r, s


def rule(lower,upper,n=20,panels=400):
    length=upper-lower
    check(0<length<=2*Q)
    # Integrated Lagrange polynomials on 0,...,n, scaled to a panel.
    weights = []
    for j in range(n+1):
        a = [F(1)]
        for i in range(n+1):
            if i != j:
                b = [F(0)]*(len(a)+1)
                for k, z in enumerate(a):
                    b[k] -= z*i/(j-i)
                    b[k+1] += z/(j-i)
                a = b
        weights.append(sum(z*n**k/(k+1) for k,z in enumerate(a)))
    check(sum(weights) == 1 and sum(map(abs, weights)) < 1000)
    # disk .018, width .005, Cauchy bound 1e7
    err = 2*10**7*F(factorial(n), n**(n+1))*F(5,18)**(n+1)
    check(err < F("5e-14"))
    for j in range(n*panels+1):
        w = weights[j % n]
        if j == n*panels:
            w = weights[n]
        elif j and j % n == 0:
            w += weights[n]
        yield lower+length*j//(n*panels), length*w//panels




data="""171298591214 -122311484783 71456299177 -45068482128 -89109475634 593316590 91022132132 -28572849471 51704996508
95836282584 -53700524625 66862632170 34064211415 -79810930938 -46250708889 -31402639792 -35671602264 -11384347247
99449015801 -39284734318 -84201409920 -29530753219 -77370046565 25003720551 55873609635 -31525446311 -31689822095
149424703466 -99410420801 56953788492 64410313478 -123114970778 76016429533 2687430178 26858801365 -35958059290
9377698663 -8342824996 -1618503655 5243755017 71741640859 34784381821 -11149087151 -6307926085 -9059636484
152374496491 -109510416404 -9796581322 -77334757999 -72163349631 -85570093483 -36507357892 20153680089 -48732385340
101898751404 -69023152768 -37215563899 66628814488 -45485011618 -65678591468 52115801297 46763379443 19095171089
89508581078 -30709263484 20725660472 -44850069142 -72771217092 37480146162 -25968175805 34526256413 25757171644
130803749582 -86478607162 -83192153055 26447327646 -75514234698 23633887352 -96495231280 -20778458820 41545431734
28129717 618771429341 25831540 -10359556 563597596095 -12488169 -176481322 -5445834359 -1278520519"""
rays="""1 0 0.985108855400 -0.410887661328 0.420848251584 2.096814876257 -0.248343021402 -0.785068380182 1.150683175582 -3.710981887259 2.381273058020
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
R=[[F(x)/10**12 for x in row.split()] for row in data.splitlines()]
check([sum(t) for t in zip(*R)]==[1]+[0]*8)
def inverse(A):
 n=len(A)
 W=[list(t)+[int(j==k) for k in range(n)] for j,t in enumerate(A)]
 for j in range(n):
    b=max(range(j,n),key=lambda k:abs(W[k][j]))
    W[j],W[b]=W[b],W[j]
    W[j]=[x/W[j][j] for x in W[j]]
    for k in range(n):
        if j!=k:W[k]=[x-W[k][j]*y for x,y in zip(W[k],W[j])]
 return [r[n:] for r in W]

# Nine rounded bright rows and their exact complementary rejection.
Gx,Gy,Wx,Wy=map(F,"-0.003502086563 0.001535671497 -0.000762402883 0.000565366573".split())
def product(x,y,u,v):
    return x*u-y*v, x*v+y*u
def norm2(x,y):
    return x*x+y*y
def minors(v):
    a,b,c,d,e,p,q,r,s=v
    t,u=product(d,e,r,s)
    return a,a*b-norm2(d,e),a*b*c+2*(t*p+u*q)-a*norm2(r,s)-b*norm2(p,q)-c*norm2(d,e)
def mix(u,v,x,y):
    return [a*x+b*y for a,b in zip(u,v)]
def dot(u,v):
    return sum(x*y for x,y in zip(u,v))
def diag(a,b,c):
    return [a,b,c,0,0,0,0,0,0]

gx,wx=norm2(Gx,Gy),norm2(Wx,Wy)
P=[z/(1-gx-wx) for z in [1-wx,1-gx,1,*product(Wx,Wy,Gx,-Gy),-Gx,Gy,-Wx,Wy]]

def coord(t):
    z,b,d,e,c,p,q,r,s=t
    return [z-b-c-2*(Gx*p-Gy*q+Wx*r-Wy*s),b,c,d,e,p,q,r,s]
def hs2(y):
    return sum(s*s for s in y[:3])+2*sum(s*s for s in y[3:])
def bounds(y,k,d=P):
    return all(min(minors(mix(d,y,k,sg)))>0 for sg in (-1,1))
# Minimum Euclidean right inverse. The kernel sign fixes the two envelopes.
indices=range(10)
cols=list(zip(*R))
V=inverse([[dot(a,b)for b in cols]for a in cols])
X=[[dot(a,b)for a in V]for b in R]
n=[(i==0)-dot(X[0],r)for i,r in enumerate(R)]
n=[-t/sum(-v for v in n if v<0) for t in n]
check(all(dot(n,u)==0 for u in cols) and all(n))
check(all(dot(a,b)==(j==k) for j,a in enumerate(cols) for k,b in enumerate(zip(*X))))
# Repair traces with the maximally mixed direction.
o=[1,P[1]/3,P[3]/3,P[4]/3,P[2]/3,P[5]/3,P[6]/3,P[7]/3,P[8]/3]
D=[mix(x,o,1,1-x[0])for x in X]
check(all(dot(a,b)==(j==k) for j,a in enumerate(cols) for k,b in enumerate(zip(*D))))
B=list(map(coord,D))
D0=list(map(coord,X))
print("null in 1e-9",*(round(x*10**9) for x in n))
print("dual hs squared ceiling",*(1+int(hs2(x)) for x in B))
print("section hs squared ceiling",*(1+int(hs2(x)) for x in D0))
print("section one norm ceiling",*(1+int(sum(map(abs,x)))for x in X))
t=F('11.12')
J={}
for row in rays.splitlines():
    i,j=map(int,row.split()[:2])
    y=list(map(F,row.split()[2:]))
    z=mix(B[j],B[i],n[i]/(n[i]-n[j]),-n[j]/(n[i]-n[j]))
    check(n[i]>0>n[j] and max(abs(a-b)for a,b in zip(z,y))<F('1e-8'))
    J[i,j]=z
check(len(J)==25)
H=[mix(b,P,3,t-1) for b in B]
def upper(i):
    for k in range(10,141):
        for j in indices:
            if n[i]*n[j]>=0:continue
            z=J[i,j] if n[i]>0 else J[j,i]
            m=F(k,10)*t/(1+abs(n[i]/n[j]))
            if min(minors(mix(P,z,m-t+1,-3)))>0:return k
print("pointwise tenths",*(upper(i)for i in indices))
check(max(map(hs2,D0))<150 and max(sum(map(abs,x))for x in X)<24)
check(max(map(hs2,J.values()))<70)
check(min(map(abs,n))>F('.022'))
# Upper envelope of each nonnegative ten-report response.
choices=[(2,4,4),(0,1,6),(0,1,6),(0,4,6),(0,1,6),
         (0,4,4),(1,3,4),(1,3,4),(2,4,5),(2,4,2)]
caps=[]
for i,(a,b,p) in enumerate(choices):
    terms=[]
    for j in indices:
        if n[i]*n[j]>0:continue
        g=(1+abs(n[i]/n[j]))/t
        terms.append(mix(P,J[i,j] if n[i]>0 else J[j,i],(t-1)*g,3*g))
    upper_form=mix(terms[a],terms[b],1-F(p,10),F(p,10))
    caps.append(next(k for k in range(1,70) if min(minors(mix(P,upper_form,F(k,10),-1)))>0))
print("combined tenths",*caps)

check(max(sum(map(abs,x))for x in X)<24)
J0=[mix(row,row,1/(3*t*abs(x)),0) for row,x in zip(H,n)]
def ceil_hs(x):return 1+isqrt(int(hs2(x)))
print("integral norm limits",*(ceil_hs(x) for x in J0))
print("pairwise maximum squared norm ceiling",1+int(max(map(hs2,J.values()))))
print("envelope squared norm ceiling",1+int(max(map(hs2,H))))
def amp(space,L):
    lo,hi=Q//20,41*Q//20
    if space:
        lo,hi=sq(lo),sq(hi)
    n=250 if space else 400
    for u,w in rule(lo,hi,panels=n):
        x=u*u//Q if space else u
        y=u-(4*Q//5 if space else 105*Q//100)
        if not space:
            y=-y
        h=cis(PI*(x-105*Q//100)//(2*Q))[0]
        if space:
            h=h*sq(2*u)//Q
        s=cis((4-L)*y)
        t=cis(8*y)
        a,b=cis(2*PI*x//Q)
        c,d=cis(-32*(u if space else sq(u)))
        vals=[s,product(*s,a,b),product(*s,c,d)]
        z=h*w//Q
        co=[z]
        for k in range(1,33):
            z=z*(4*y)//(k*Q)
            co.append(z)
        yield co,t,[(a//q,b//q) for (a,b),q in zip(vals,(1,Q,Q))]
def fourier(space,L):
    # Each block holds the Taylor data for three amplitudes at one center.
    centers=range(4-L,L,8)
    out={m:[[0]*33 for _ in range(6)] for m in centers}
    for co,(a,b),z in amp(space,L):
        for m in centers:
            data=out[m]
            for j,(r,s) in enumerate(z):
                re,im=data[2*j:2*j+2]
                for k,c in enumerate(co):
                    re[k]+=r*c
                    im[k]+=s*c
                u,v=product(r,s,a,b)
                z[j]=(u//Q,v//Q)
    for m in centers:
        for j in range(3):
            re,im=out[m][2*j:2*j+2]
            for k,(r,s) in enumerate(zip(re,im)):
                if k%2:r,s=-s,r
                if k%4>=2:r,s=-r,-s
                re[k],im[k]=r//Q,s//Q
    return out


N=65536
def band():
    for m in range(N+1):
        u=Q//20+2*Q*m//N
        f=cis(PI*(u-105*Q//100)//(2*Q))[0]
        yield [f,0]+[f*v//Q for v in (*cis(2*PI*u//Q),*cis(-32*sq(u)))]
def integralrows(space,L,s):
    def evaluate(row,j):
        v=0
        for x in row[::-1]:
            v=x+(v*j//(4*s))
        return v
    for c,h in fourier(space,L).items():
        for j in range(-4*s,4*s+(c+4==L)):
            yield [evaluate(x,j) for x in h]

def features(x):
    a,b,c,d,e,f=x
    return [a*a+b*b,c*c+d*d,e*e+f*f,2*(a*c+b*d),2*(b*c-a*d),
            2*(a*e+b*f),2*(b*e-a*f),2*(c*e+d*f),2*(d*e-c*f)]
def estimate(label,samples,N,scale):
    coeffs=[[int(x*Q) for x in row]for row in J0]
    typ=[[row for row,x in zip(coeffs,n) if x*sig>0] for sig in (1,-1)]
    totals=[0,0,0]
    for j,y in enumerate(samples):
        w=1 if j in (0,N) else 2
        values=features(y)
        for i,arr in enumerate(typ):
            totals[i]+=w*min(dot(row,values) for row in arr)
        totals[2]+=w*Q*sum(values[:3])
    check(j==N)
    nums=[F(x,2*Q**3)*scale for x in totals]
    print(label,"envelopes and trace in 1e-9",*(a*10**9//1 for a in nums))
    return nums
if __name__=="__main__":
    c=estimate("E",band(),N,F(2,N))
    check(min(c[:2])>F(".2264") and abs(c[2]-3)<F("1e-8"))
    for space in (False,True):
        s=64
        L=80
        c=estimate("X" if space else "T",integralrows(space,L,s),2*s*L,F(Q,2*s*PI))
        check(min(c[:2])>F(".2127") and c[2]>F("2.99994"))

check(max(ceil_hs(x) for x in J0)<=26 and sum(ceil_hs(x) for x in J0)<110)
check(max(map(hs2,B))<150)
eta=F('.01075')
check(t*(1+eta*F('6.81')/(1-2*eta))<F('11.96'))
EVENTS="""0.5000000000 0.5000000000 0.5000000000 0.6366197724 -0.0000000000 -0.1367836961 -0.0480911987 -0.1058653823 -0.0778463744
0.0026385088 0.6162055862 0.0000159475 -0.0453161449 0.0147241080 -0.0000828066 0.0002601517 -0.0004877433 -0.0042932779
0.0014014283 0.4083591887 0.0000101791 -0.0407052777 0.0067712209 -0.0000391500 0.0002322471 0.0014509950 -0.0032722142"""
IMPULSE="0.2633561875 -7.5015432973 8.2474267104 0.5532979308 -0.3352526425 0.5026365521 1.3829877342 1.2416287109 -0.3730545180"


def trial():
    a,b,c,d,e,h,k,m,u=map(F,IMPULSE.split())
    probe=[1,b,d,e,c,h,k,m,u]
    for tag,row in zip("ETX",EVENTS.splitlines()):
        a,b,c,d,e,h,k,m,u=map(F,row.split())
        event=[a,b-a,d,e,c-a,h-2*Gx*a,k+2*Gy*a,m-2*Wx*a,u+2*Wy*a]
        mass=dot(event,o)
        for visibility in (F(1,12),F(2,25)):
            target=mix(event,[1]+[0]*8,visibility,(1-visibility)*mass)
            response=[dot(z,target) for z in D]
            lo=max(min(-z/n0,(1-z)/n0) for z,n0 in zip(response,n))
            hi=min(max(-z/n0,(1-z)/n0) for z,n0 in zip(response,n))
            check(lo<hi)
            bit=[round((z+y*(lo+hi)/2)*2**20) for z,y in zip(response,n)]
            check(min(bit)>0 and max(bit)<2**20)
            achieved=[dot(bit,k)/2**20 for k in cols]
            check(max(abs(a-b) for a,b in zip(target,achieved))<F('.000002'))
            print(tag,visibility,'20-bit',*bit)
            print('signed x 1e9',round(dot(probe,achieved)*10**9),round(dot(probe,target)*10**9))
            check(dot(probe,achieved)<F('-.12') if tag!='E' else dot(probe,achieved)>F('.5'))
if __name__=='__main__':
    trial()
    print("PASS")
