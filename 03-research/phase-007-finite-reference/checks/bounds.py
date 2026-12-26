"""Rational outward tests for finite-reference resource boundaries. No file inputs."""
from fractions import Fraction as F
from math import isqrt


def check(ok, what):
    if not ok:
        raise ArithmeticError(what)


def display(x):
    unit = 10**12
    def fmt(n):
        return "%d.%012d" % divmod(n, unit)
    a, b = x
    check(0 <= a <= b and b-a < F(1,10**10), "width or sign")
    return "["+fmt(a*unit//1)+", "+fmt(-(-b*unit//1))+"]"


def atan(n):
    s = sum(F((-1)**k,(2*k+1)*n**(2*k+1)) for k in range(40))
    return s, s+F(1,81*n**81)


A,B = atan(5)
C,D = atan(239)
pl = F("3.1415926535897932384626433832795028841971")
pu = pl+F(1,10**40)
check(pl < 16*A-4*D < 16*B-4*C < pu,"Machin")
c = F(27,8)/pu**2, F(27,8)/pl**2
eta = F(4,5)
half = F(1,2)


def cosine(x,n):
    term = F(1)
    total = term
    for k in range(1,n+1):
        term *= -x*x/((2*k-1)*(2*k))
        total += term
    return total


def visibility(d):
    if d == 1:
        return F(0),F(0)
    return cosine(pu/(d+1),15),cosine(pl/(d+1),16)


def read(lower):
    x = F(lower)
    return x, x+F(1,10**19)


keep = read("0.6648688616805381734")
free = read("0.6687342123686308999")
pulse = read("0.6676230018620066468")
middle = tuple((x+y)/2 for x,y in zip(keep,free))
vis = [None]+[visibility(d) for d in range(1,257)]
check(all(vis[d][1]<vis[d+1][0] for d in range(1,256)), "dimension ordering")


def score(d,base):
    return tuple(half+z*(p-half) for z,p in zip(vis[d],base))


for name,base in (("ideal",free),("pulse-C",pulse)):
    for target,t in (("strict",keep),("half",middle)):
        s = (t[0]-half)/(base[1]-half),(t[1]-half)/(base[0]-half)
        d = next(n for n in range(2,257) if vis[n][0]>s[1])
        check(vis[d-1][1]<s[0], "adjacent test")
        lo,hi = score(d-1,base),score(d,base)
        check(lo[1]<t[0]<=t[1]<hi[0], "comparison")
        print(name, target, "visibility",display(s),"first d",d)
        print("  previous",display(lo),"qualifies",display(hi))
        check(s[0]**2>1/(1+eta*c[0]), "frontier branch")
        cap = tuple(k/(1+k)*(1-(1-eta)*z*z) for k,z in zip(c,reversed(s)))
        print("  joint Fisher supremum",display(cap))
for d in (5,16,24,32,40,64):
    print("case",d,"V",display(vis[d]),"pulse-C",display(score(d,pulse)))


def critical(k):
    return eta*k/(1+eta*k)


root = isqrt(2*10**60)
s2 = F(root,10**30),F(root+1,10**30)
check(F(1,5)<critical(c[0])<critical(c[1])<F(7,32), "switch")
check((pu/7)**2<critical(c[0]),"sine d>=6")
for d,h in [(1,(0,0)),(2,(half,half)),(3,tuple(12-8*x for x in reversed(s2))),
            (4,(F(25,32),)*2)]:
    check(1-h[1]>critical(c[1]), "small dimension")
    print("tag optimum d",d,display(tuple(eta*k*x for k,x in zip(c,h))))
print("tag optimum d >= 5",display(tuple(map(critical,c))))
print("unpriced reference",display(tuple(eta*k/(1+k) for k in c)))


def mixed(protected):
    # FQ11, e_n are edge indices 1..24. R is block diagonal by dimers.
    pop = [F(4+2*(i%2),124) for i in range(25)]
    check(sum(pop)==1, "p")
    EA = list(range(1,12,2))+list(range(14,25,2))
    EB = list(range(2,25,2))
    w = [(a+b)/2 for a,b in zip(pop[1:],pop)]
    x = [(a-b)/(a+b) for a,b in zip(pop[1:],pop)]
    h = sum(t*(1-y*y) for t,y in zip(w,x))
    r = F(1,5)
    check(h==F(144,155) and set(x)=={-r,r}, "moments")
    for edges in (EA,EB):
        check(len({j for i in edges for j in (i-1,i)})==24,"blocks")
        check(sum(w[i-1]*(1-x[i-1]**2) for i in edges)==h/2,"square")
        check(sum(x[i-1] == r for i in edges)==(6 if edges==EA else 0),"orientation")
    base = eta+((1-eta)*(1-h) if protected else 0)
    lamA = tuple(base*k/(2+k) for k in c)
    def longitudinal(v):
        return base-eta*h*(1-v)/(1-r*r*v*v)
    def transverse(v,k):
        return eta*k*h/2*(1-v)/(1-r*v)
    left,right = F(0),F(1)
    for i in range(48):
        m = (left+right)/2
        if longitudinal(m) < transverse(m,c[0]):
            left=m
        elif longitudinal(m) > transverse(m,c[1]):
            right=m
        else:
            raise ArithmeticError("separate pi precision")
    check(longitudinal(left)<transverse(left,c[0]) and
          longitudinal(right)>transverse(right,c[1]),"bracket")
    lamB = longitudinal(left),longitudinal(right)
    gap = lamB[0]-lamA[1],lamB[1]-lamA[0]
    check(gap[0]>0,"strict improvement")
    print("paired d=25","all" if protected else "hits","v",display((left,right)))
    print("  A",display(lamA),"B",display(lamB),"gap",display(gap))


mixed(True)
mixed(False)
print("PASS rational outward comparisons")
