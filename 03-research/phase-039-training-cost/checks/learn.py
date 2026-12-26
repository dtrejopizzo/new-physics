"""Two training budgets on the same nine known states."""
from fractions import Fraction as F
from hashlib import sha256
from math import factorial
from pathlib import Path


def check(ok):
    if not ok:
        raise ArithmeticError("calibration ceiling")


def receipt(name, digest):
    base = Path(__file__).resolve().parent
    path = base / Path(name).name
    if not path.is_file():
        path = base.parent.parent / name
    r = path.read_bytes()
    check(sha256(r).hexdigest() == digest)
    return r.decode().splitlines()


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def inverse(A):
    n = len(A)
    W = [r+[int(j==k) for k in range(n)] for j,r in enumerate(A)]
    for j in range(n):
        k = max(range(j,n), key=lambda i: abs(W[i][j]))
        W[k],W[j] = W[j],W[k]
        W[j] = [x/W[j][j] for x in W[j]]
        for i in range(n):
            if i != j:
                W[i] = [x-W[i][j]*y for x,y in zip(W[i],W[j])]
    cols = list(zip(*(r[n:] for r in W)))
    for j,u in enumerate(cols):
        check(all(dot(a,u)==int(i==j) for i,a in enumerate(A)))
    return cols


def detpos(M):
    # Sylvester via successive real positive pivots.
    d = F(1)
    while M:
        v = M[0][0]
        check(v > 0)
        d *= v
        M = [[a-b*r[0]/v for a,b in zip(r[1:],M[0][1:])] for r in M[1:]]
    return d


def product(z,w):
    a,b = z
    c,d = w
    return a*c-b*d,a*d+b*c


def conj(z):
    return z[0],-z[1]


def norm(z):
    return dot(z,z)


def sic():
    # Real rational substitutes. Retain common 1/sqrt(2) until squaring.
    h = F("1.000007761988")
    b = F(".866025403784")
    check(abs(h*h*(1-g-w)-1)<F("1e-11"))
    check(abs(b*b-F(3,4))<F("1e-11"))
    for j in range(3):
        for t in [(1,0),(-F(1,2),b),(-F(1,2),-b)]:
            v = [(0,0)]*3
            v[j] = (1,0)
            v[(j+1)%3] = (-t[0],-t[1])
            a,c,u = v
            u = (h*u[0],h*u[1])
            a = tuple(x-y for x,y in zip(a,product(G,u)))
            c = tuple(x-y for x,y in zip(c,product(W,u)))
            r = [norm(c),*product(c,conj(a)),norm(u),
                 *product(u,conj(a)),*product(u,conj(c))]
            yield [1]+[F(x,2) for x in r]


def dual(u):
    a,b,d,e,c,p,q,r,s = u
    check(a == 1)
    y = [a-b-c-2*(G[0]*p-G[1]*q+W[0]*r-W[1]*s),b,c,d,e,p,q,r,s]
    # Printed-coefficient test 9 P - B > 0, P inverse printed Gram.
    P = [1-w,1-g,1,*product(W,conj(G)),-G[0],G[1],-W[0],W[1]]
    a,b,c,d,e,p,q,r,s = [9*x/(1-g-w)-z for x,z in zip(P,y)]
    x,z,t = (d,e),(p,q),(r,s)
    check(a>0 and a*b>norm(x))
    check(a*b*c+2*dot(product(x,t),z)>a*norm(t)+b*norm(z)+c*norm(x))
    check(dot(y[:3],y[:3])+2*dot(y[3:],y[3:])<119)
    return [u[k] for k in (2,3,5,6,7,8)]


def exp_lower(x):
    check(x>=0)
    return sum(x**k/factorial(k) for k in range(101))


t = receipt("phase-032-three-packets/experiments/marginals.txt",
            "d6416d5ebd2155b52a4cac260e6858ec9cd55b5f65d5924882db1dfe9c63bfe5")
C = [list(map(F,r.split()[1:])) for r in t if r.startswith("cov ")]
check(len(C)==6 and max(sum(map(abs,r)) for r in C)+F("2e-7")<F("2.15"))
t = receipt("phase-038-common-accuracy/experiments/common.txt",
            "3fd3115fd1ab1558ed09a32d07a47f982189efdcf8f6e3bd99ae801c51451223")
A = [[F(int(x),10**12) for x in r.split()] for r in t[4:13]]
G = (F("-.003502086563"),F(".001535671497"))
W = (F("-.000762402883"),F(".000565366573"))
g,w = norm(G),norm(W)
Z = [dual(u) for u in inverse(A)]
factor = F(".04")**2*F("2.15")
check(max(factor*dot(a,a) for a in Z)<F(".25"))
check(F("1.005")**2*F("119.000001")*4/3<161)

prod = F(1)
for rho in sic():
    p = [round(dot(r,rho),8) for r in A]
    check(min(p)>0)
    mu = [dot(p,v) for v in zip(*Z)]
    X = [[x-y for x,y in zip(v,mu)] for v in Z]
    V = [[factor*sum((s+F(".00051"))*a*b for a,b,s in zip(u,v,p))
          for v in zip(*X)] for u in zip(*X)]
    prod *= detpos([[int(j==k)-18*x for k,x in enumerate(row)]
                    for j,row in enumerate(V)])
print("determinant product x 1e12 floor",int(prod*10**12))
check(prod>F("7e-10"))

m = 2700000000
d,R,u = F(".0000628"),F(".0000252"),F(".00088")
eta = F(".0005")*F("17.02")+24*F("1.1e-9")+u
check(eta<F(".0094") and 3*F("13.21")*eta/(1-2*eta)+F("1e-6")<F(".38"))
check(F(".000024013942")+R+2*eta*F(".624")*d<F(".00005"))
check(F(".000010663247")+F(".624")*d<F(".00005"))
print("launches",9*m,"eta x 1e10",int(eta*10**10))

# Probability of each failure, upper rounded by analytic bounds.
x = 4*m*d*d
check(x>9 and x/9<F("2.18")**2)
p1 = 255*(x/9)**4*F("2.18")/exp_lower((x-9)/2)
p2 = 4590/exp_lower(2*m*u*u/161)
check(25**2*17<F(".002")**2*m)
check(F(1,2)/(1-F(".002"))<F(18,34))
check((54+17*m*R*R)/625<F(".15"))
check(38000**2*prod>1)
p3 = 38000/(F(".85")*exp_lower(17*m*R*R/2))
print("failure upper x 1e9",*[1+int(p*10**9) for p in (p1,p2,p3)])
check(p1+p2+p3<F(".05"))

# Simpler reserve without the spectral covariance or determinant test.
m=6000000000
d,u=F(".0000416"),F(".000408")
eta=F(".0005")*18+24*F("1.1e-9")+u
check(3*F("13.21")*eta/(1-2*eta)+F("1e-6")<F(".38"))
check(F(".000024013942")+F(".624")*d<F(".00005"))
x=4*m*d*d
check(x>9 and x/9<F("2.15")**2)
q1=255*(x/9)**4*F("2.15")/exp_lower((x-9)/2)
q2=4590/exp_lower(2*m*u*u/161)
check(q1+q2<F(".05"))
print("simple launches",9*m,"failure upper x 1e9",1+int((q1+q2)*10**9))
print("PASS")
