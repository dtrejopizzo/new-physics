"""Ungrouped LF4. Prior synthesis and normalization of phase 032 nine.py."""
from fractions import Fraction as F
from math import factorial, isqrt


def check(v):
    if not v:
        raise ArithmeticError("clocked comparison failed")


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


def rule(n, panels):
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
        yield Q//20+2*Q*j//(n*panels), 2*Q*w//panels


def start():
    data = [[[0, 0] for _ in range(384)] for j in range(3)]
    mr = mi = cr = ci = 0
    for u, weight in rule(20, 400):
        v = sq(u*(8*Q-u)//Q)
        phi = cis(PI*(u-105*Q//100)//(2*Q))[0]
        amp = weight*phi//sq(2*PI*v//Q)
        phase = -32*sq(u)
        a,b = cis(phase)
        mr += weight*phi*phi*a//Q**3
        mi += weight*phi*phi*b//Q**3
        a,b = cis(phase-2*PI*u//Q)
        cr += weight*phi*phi*a//Q**3
        ci += weight*phi*phi*b//Q**3
        r, s = Q-u//4, -v//4
        init = [cis(32*u+t) for t in (0, 2*PI*u//Q, phase)]
        x, y = amp, 0
        for j in range(384):
            x,y = (x*r-y*s)//Q,(x*s+y*r)//Q
            for line,(a,b) in zip(data,init):
                line[j][0] += x*a-y*b
                line[j][1] += y*a+x*b
    return [[(x//Q,y//Q) for x,y in line] for line in data], (mr,mi), (cr,ci)


def propagate(ini):
    # Open chain indexed by 1,...,769. Input site -1 has index 384.
    sc = sq(385*Q)
    sine = [cis(PI*j//770)[1]*Q//sc for j in range(1540)]
    eig = []
    for n in range(1,770):
        r = s = 0
        for j,(x,y) in enumerate(ini):
            h = sine[((384-j)*n)%1540]
            r += h*x
            s += h*y
        a,b = cis(-448*(Q-cis(PI*n//770)[0]))
        eig.append(((r*a-s*b)//(Q*Q),(s*a+r*b)//(Q*Q)))
    result = {}
    for j in range(-384,385):
        r = s = 0
        for n,(x,y) in enumerate(eig,1):
            h = sine[((385+j)*n)%1540]
            r += h*x
            s += h*y
        result[j] = (r//Q,s//Q)
    return result


def product(x,y):
    a,b = x
    r,s = y
    return a*r+b*s, a*s-b*r



SIGMA=F(999637,1000000)
UNIT=10**40

def coeffs(n, a):
    # coefficients of T_n(a*x) in T_j(x) basis
    v, w = [F(1)], [F(0), a]
    for k in range(1, n):
        r = [F(0)]*(k+2)
        for j, b in enumerate(w):
            r[abs(j-1)] += a*b
            r[j+1] += a*b
        for j, b in enumerate(v):
            r[j] -= b
        v, w = w, r
    return w


def pair_sum(x,y):
    return (x[0]+y[0],x[1]+y[1])


def column(x, y, j):
    return pair_sum(product(x[j],y[j]),product(x[-j],y[-j]))


def fold(x,y,p):
    return [tuple(a*UNIT//b for a in column(x,y,j))
            for j,b in enumerate(p,41)]


def raw(f,gs,p,weights,s,m,cross):
    data=[]
    m0,m1=[x*(UNIT//Q) for x in m]
    h0,h1=[x*(UNIT//Q) for x in cross]
    for start in (0,1):
        signals=[fold(f,g,p) for g in gs]
        for k,w in enumerate(weights):
            first=(start+k)%2
            for i in range(-first,len(p),2):
                block=range(max(0,i),min(len(p),i+2))
                mass=sum(p[j] for j in block)
                avgs=[[sum(p[j]*signal[j][l] for j in block)//mass
                       for l in range(2)] for signal in signals]
                (x,y),(a,b)=avgs
                row=[UNIT**2,x*x+y*y-UNIT**2,2*x*UNIT,-2*y*UNIT,
                     a*a+b*b-UNIT**2,2*(a-m0)*UNIT,-2*(b-m1)*UNIT,
                     2*(x*a+y*b-h0*UNIT),-2*(x*b-y*a-h1*UNIT)]
                a0=mass*s*w/(2*Q**2*UNIT**2)
                data.append([a0*v for v in row])
                for signal,(r,t) in zip(signals,avgs):
                    for j in block:
                        u,v=signal[j]
                        signal[j]=(2*r-u,2*t-v)

    check(len(data)==8625)
    return data+[[F(j==0)-sum(col) for j,col in enumerate(zip(*data))]]

def setup():
    ini,m,cross=start()
    f,delay,shift=map(propagate,ini)
    p=[column(f,f,j)[0] for j in range(41,385)]
    s=F(sum(p),Q**2)
    w=coeffs(49,1/SIGMA)
    weights = [x/sum(w) for x in w[1::2]]
    check(F(min(p),Q**2)>F("7e-9"))
    return raw(f,[delay,shift],p,weights,s,m,cross),tuple(F(v,Q) for v in m+cross)

# Real orthonormal coordinates in the Gram-Schmidt basis. One unit is 1/L.
L=10**24
Ztext="""0.052639374704065121 0.058902432505974121 -0.02428345159806174 -0.014252810569996686 0.0047694075838186989 -0.010392689143009913 -0.00062390339750503755 0.0068601066682176933 -0.013857641582031292
0.023232788208015314 0.0040150507037039831 0.035647634014387579 0.00033780968166239374 -0.0025522772256904316 -0.0035320018037002104 0.00058174699139826715 0.0016214087278043593 -0.010312939184969273
-0.013351217108014044 -0.015252841790828775 0.0067498190537248091 0.0068409758710528306 -0.0014569917148975122 0.0051577315997715627 -0.0041776126910287124 0.0035637829379103589 -0.0012977599671264556
0.0058777835497892143 0.0030483624579797542 0.0047760657508146105 -0.00050762929887118843 0.0046533130637609887 -0.005163415414543457 -0.0022737446421133233 -0.0018244052009409025 -0.0054584146216394959
-0.00092922636696927822 -0.00051229229779918475 -0.0012346260490797302 -0.0004640255742028436 0.0088933962727261034 0.023245264655926499 0.0014124203216489071 0.033114022554927534 0.020275138499204759
0.00059822483349869309 0.00038158530346991027 0.00054730616658480878 0.0087806030432987358 0.00038064206465673238 0.00046305817164516414 0.020928868887110555 -0.018972344874988119 0.032138750569605481
0.0010607096724972861 -0.0014503940637249177 -0.0014634504616511954 -0.0035004347569916757 0.00043921845569124473 0.03662378286426838 -0.016854944488088434 0.42630114383827133 0.002423791259753766
-0.00068850023611151726 -0.00019957385278972429 -0.001793171737187794 -0.0045072177742978862 0.0013369338058966823 0.018950447464785612 0.030629048169114333 0.0033731573780548898 0.42348036716351606"""
Z=[[int(F(x)*L) for x in row.split()] for row in Ztext.splitlines()]
ETA=L//10**5
A2=isqrt(L*L//2)
A6=isqrt(L*L//6)

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

def transform(m):
    # Columns are responses to I/3 and the eight traceless unit generators.
    x,y,u,v=[int(t*L) for t in m]
    h=isqrt(L**2-x*x-y*y-u*u-v*v)
    columns=[]
    for j in range(9):
        a,b,c,d,e,f,g,k=[L*(j==i+1) for i in range(8)]
        m11=(j==0)*(L//3)-a*A2//L+b*A6//L
        m22=(j==0)*(L//3)-2*b*A6//L
        r,t,p,q,l,s=[z*A2//L for z in (c,d,e,f,g,k)]
        # B=J Y J^*, J=(1,0,-U/h;0,1,-W/h;0,0,1/h).
        z=m22*L**2//(h*h)
        m11+=-2*(u*l-v*s)//h+(u*u+v*v)*z//(L*L)
        r+=-(x*l-y*s+u*p-v*q)//h+(u*x+v*y)*z//(L*L)
        t+=(x*s+y*l-u*q-v*p)//h+(v*x-u*y)*z//(L*L)
        columns.append([int(j==0)*L,m11,r,t,z,p*L//h-x*z//L,q*L//h+y*z//L,
                        l*L//h-u*z//L,s*L//h+v*z//L])
    return columns

def convert(row,T):
    r=[int(x*L) for x in row]
    return [dot(r,v)//L for v in T]

def matrix(y):
    a,b,d,e,f,g,p,q=y
    x=(a*A2+b*A6)//L
    z=(-a*A2+b*A6)//L
    return [x,z,-x-z]+[v*A2//L for v in (d,e,f,g,p,q)]

def positive(t,M):
    a,b,c,d,e,f,g,p,q=M
    a+=t
    b+=t
    c+=t
    s=a*b-d*d-e*e
    return a>0 and s>0 and (s*c-a*(p*p+q*q)-b*(f*f+g*g)+2*((d*p-e*q)*f+(d*q+e*p)*g))>0

def end(M):
    lo,hi=0,2*L
    check(positive(hi,M))
    while hi-lo>1:
        t=(lo+hi)//2
        if positive(t,M):
            hi=t
        else:
            lo=t
    return hi

def oracle(r):
    # Projection of H / eta onto trace-one states. Certification below does
    # not require the correctness or optimality of the projection formula.
    h=[dot(row,r)//r[0] for row in Z]
    M=matrix(h)
    a,b,c,d,e,f,g,p,q=M
    top=end([-x for x in M])
    low=-end(M)
    if -3*low<=ETA:
        return top,[x*L//ETA for x in h]
    rank1=2*top+low>=ETA
    t=top if rank1 else low
    A=a*a+d*d+e*e+f*f+g*g
    B=b*b+d*d+e*e+p*p+q*q
    C=c*c+f*f+g*g+p*p+q*q
    S=[(A-B)*A2//L,(A+B-2*C)*A6//L]
    S+=[2*A2*x//L for x in (-c*d+f*p+g*q,-c*e+g*p-f*q,-b*f+d*p-e*q,
                              -b*g+d*q+e*p,-a*p+d*f+e*g,-a*q+d*g-e*f)]
    Y=[(v+t*x)*2*L//(6*t*t-A-B-C) for v,x in zip(S,h)]
    if not rank1:
        Y=[(2*x*L-(ETA+3*t)*y)//(2*ETA) for x,y in zip(h,Y)]
    return top,Y

# Symmetric tensor calculation in 1/L units, Hermitian entries as integer pairs.
IJ=[(i,j) for i in range(3) for j in range(i+1)]
AB=[(i,j) for i in range(9) for j in range(i+1)]
CD=[(i,j) for i in range(6) for j in range(i+1)]
def blank():
    return [[[0,0] for j in CD] for i in AB]

def accumulate(tensor,r,y):
    check(dot(r,r)<9*r[0]**2)
    a,b,c,d,e,f,g,h,k=matrix(y)
    z=L//3
    D=[[(z+a,0),(d,-e),(f,-g)],[(d,e),(z+b,0),(h,-k)],
       [(f,g),(h,k),(z+c,0)]]
    pairs=[]
    for l,m in CD:
        i,j=IJ[l]
        s,t=IJ[m]
        # D_ik D_jl + D_il D_jk, normalized in Sym^2.
        a,b=D[i][s]
        c,d=D[j][t]
        e,f=D[i][t]
        g,h=D[j][s]
        q=isqrt((1+(i==j))*(1+(s==t))*L*L)
        pairs.append(((a*c-b*d+e*g-f*h)//q,(a*d+b*c+e*h+f*g)//q))
    for row,(i,j) in zip(tensor,AB):
        coef=9*r[i]*r[j]//r[0]
        for dest,(x,y) in zip(row,pairs):
            dest[0]+=coef*x
            dest[1]+=coef*y

def conj(a):
    return a[0],-a[1]

def minus(a,b):
    return a[0]-b[0],a[1]-b[1]

def cmul(a,b):
    return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]

def full(tensor):
    M=[[(0,0)]*54 for _ in range(54)]
    for row,(i,j) in zip(tensor,AB):
        for (p,q),(s,t) in zip(row,CD):
            check(s!=t or q==0)
            z=p//L,q//L
            for a,b in ((i,j),(j,i)):
                M[6*a+s][6*b+t]=z
                M[6*a+t][6*b+s]=conj(z)
    return M

def approximate(M):
    # Only a choice of multiplier. Exact sign tests do not trust this inverse.
    A=[r.copy()+[(L*(i==j),0) for j in range(54)] for i,r in enumerate(M)]
    for j in range(54):
        A[j][j]=(A[j][j][0]+L//100000,0)
    for j in range(54):
        diag=A[j][j][0]
        check(diag>0)
        A[j]=[(x*L//diag,y*L//diag) for x,y in A[j]]
        for i in range(54):
            if i!=j:
                a,b=A[i][j]
                A[i]=[(x-(a*p-b*q)//L,y-(a*q+b*p)//L)
                      for (x,y),(p,q) in zip(A[i],A[j])]
    return [r[54:] for r in A]

def exact(M,level,N=None):
    def sym(i,j):
        return minus(N[i][j],(-N[j][i][0],N[j][i][1]))
    def get(i,j):
        a,b=M[i][j]
        a-=level*(i==j)
        if N is None:
            return a,b
        x,y=minus(sym(i,j),sym(6*(j//6)+i%6,6*(i//6)+j%6))
        return (20000000*a+x,20000000*b+y)
    A=[[get(i,j) for j in range(54)] for i in range(54)]
    check(all(A[i][j]==conj(A[j][i]) for i in range(54) for j in range(54)))
    den=1
    for j in range(54):
        pivot,zero=A[j][j]
        check(zero==0)
        if pivot<=0:
            return j
        for i in range(j+1,54):
            for k in range(j+1,i+1):
                a,b=A[i][k]
                c,d=cmul(A[i][j],conj(A[k][j]))
                x,r=divmod(pivot*a-c,den)
                y,s=divmod(pivot*b-d,den)
                check(r==s==0)
                A[i][k]=x,y
        den=pivot
    return 54

def certify_tensor(tensor):
    M=full(tensor)
    N=approximate(M)
    simple=exact(M,L//1000000)
    improved=exact(M,L//200,N)
    print("tensor pivots",simple,improved,"thresholds 1e-6 0.005")
    check(simple<54 and improved==54)

# Integrated rows of phase 033, including the signed coordinates of its row 7.
EVENTS="""0.5000000000 0.5000000000 0.5000000000 0.6366197724 -0.0000000000 -0.1367836961 -0.0480911987 -0.1058653823 -0.0778463744
0.0026385088 0.6162055862 0.0000159475 -0.0453161449 0.0147241080 -0.0000828066 0.0002601517 -0.0004877433 -0.0042932779
0.0014014283 0.4083591887 0.0000101791 -0.0407052777 0.0067712209 -0.0000391500 0.0002322471 0.0014509950 -0.0032722142"""
IMPULSE="0.2633561875 -7.5015432973 8.2474267104 0.5532979308 -0.3352526425 0.5026365521 1.3829877342 1.2416287109 -0.3730545180"

def trials(data,G,T,ys):
    from hashlib import sha256
    x,y,u,v=G
    a,b,c,d,e,f,g,h,l=map(F,IMPULSE.split())
    probe=[1,b,d,e,c,f,g,h,l]
    zz=sum(abs(z) for z in (a,b,c))+2*sum(map(abs,(d,e,f,g,h,l)))
    check(zz<26)
    print("witness mass x 1e6",round(zz*10**6))
    for tag,values in zip("ETX",EVENTS.splitlines()):
        a,b,c,d,e,f,g,h,l=map(F,values.split())
        event=[a,b-a,d,e,c-a,f-2*x*a,g+2*y*a,h-2*u*a,l+2*v*a]
        func=[round(dot(s,event)) for s in T]
        bits=[]
        output=[0]*9
        for j,z in enumerate(ys):
            numerator=dot(func[1:],z)*8000000+func[0]*L*8741593
            prob=round(F(numerator*(2**20),8741593*L**2))
            bits.append(prob)
            for k,r in enumerate(data[j]):
                output[k]+=int(L*r)*prob
        check(min(bits)>0 and max(bits)<2**20)
        state=[F(o,L*2**20) for o in output]
        signed=dot(probe,state)
        ideal=F(92,100)*F(func[0],L)+F(8,100)*dot(probe,event)
        check(abs(signed-ideal)<F('.00003'))
        print(tag,"cutoffs",min(bits),max(bits),bits[-1],
              sha256(b"".join(p.to_bytes(3,"big") for p in bits)).hexdigest())
        print(tag,"map x 1e9",*[round(o*10**9) for o in state])
        print(tag,"signed x 1e9",round(signed*10**9),round(ideal*10**9))
        if tag!="E":check(signed<-F('.12'))

def test(data,G):
    ys=[]
    tensor=blank()
    T=transform(G)
    check(max(sum(map(abs,x)) for x in T)<2*L)
    check(max(sum(map(abs,x)) for x in Z)<L)
    val=sum(Z[i][i+1] for i in range(8))
    check(abs(val-L)<10**10)
    S=[[0]*9 for i in range(8)]
    lower=F(8741593,10**8)
    upper=0
    high=0
    least=L
    counts=0
    for row in data:
        R=convert(row,T)
        check(R[0]>0)
        least=min(R[0],least)
        top,y=oracle(R)
        ys.append(y)
        accumulate(tensor,R,y)
        high=max(high,top)
        upper+=top*R[0]
        check(dot(y,y)<F(667,1000)*L**2)
        check(positive(L//3+10**14,matrix(y)))
        for j,r in enumerate(S):
            for k,x in enumerate(R):
                r[k]+=y[j]*x
        counts+=1
    print("reports",counts,"min center floor 1e18",least*10**18//L)
    print("linear trace floor 1e12",val*10**12//L)
    print("dual sum ceiling 1e12",-(-upper*10**12//L**2),"max score ceiling 1e6",-(-high*10**6//L))
    print("moment residuals in 1e-12, nearest")
    for i,row in enumerate(S):
        print(*[round((F(z,L**2)-lower*(i+1==j))*10**12) for j,z in enumerate(row)])
    d=[[(F(x,L**2)-lower*(i+1==j)) for j,x in enumerate(row)] for i,row in enumerate(S)]
    print("residual l2 ceiling 1e12",1+isqrt(int(sum(x*x for row in d for x in row)*10**24)))
    check(counts==8626 and high<L and least>10**12)
    check(upper*10**9<87416100*L**2)
    check(sum(x*x for row in d for x in row)<F('0.000000014')**2)
    certify_tensor(tensor)
    trials(data,G,T,ys)
    return S

if __name__=="__main__":
    data,G=setup()
    print("Gram",*(round(t*10**14) for t in G))
    print("rejection",*(round(x*10**12) for x in data[-1]))
    test(data,G)
    print("PASS")
