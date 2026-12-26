"""Rational bounds for the weak-ray counterexample and the two fixed analyzers."""
from contextlib import redirect_stdout
from fractions import Fraction as F
from hashlib import sha256
from io import StringIO
from pathlib import Path
from runpy import run_path


def check(ok):
    if not ok:
        raise ArithmeticError("weak direction")


def load_checked(name, digest):
    path = Path(__file__).with_name(name)
    check(sha256(path.read_bytes()).hexdigest() == digest)
    with redirect_stdout(StringIO()):
        return run_path(str(path))


# third.py checks both dependencies and encloses the two principal cosines.
base = load_checked("third.py", "38c4e5274eb2a7a02419c825d5b3a85ca3cc89fdb2ff0699a187ea93b189f27d")["base"]
A, P, Q, mul = [base[key] for key in ("A", "P", "Q", "mul")]
ix = range(4)
x = list(map(F, ["-2.712907", "1.884942", "-161.831840", "223.613169"]))
y = list(map(F, ["-1.173037", ".517494", "13.246531", "-3.941949"]))
z = [a+b/5 for a,b in zip(x,y)]


def dot(a,b):
    return sum(a[i]*A[i][j]*b[j] for i in ix for j in ix)


def price(v, a, b, proj):
    # Signed projector representation of B in the nonorthogonal A metric.
    w = [[(a if i<2 else -b)*A[i][j]/A[i][i] for j in ix] for i in ix]
    t = mul(proj,w)
    bv = [2*sum((t[i][j]-(w[i][j] if i>=2 else 0))*v[j] for j in ix) for i in ix]
    return dot(v,bv)/dot(v,v)


check(dot(x,y)>-F(".001") and F(".999")<dot(x,x)<F("1.041") and dot(z,z)<F("1.041"))
for v,low,high in [(x,(".003",".024"),(".004",".025")),
                   (z,(".042",".019"),(".044",".020"))]:
    for i,(a,b,proj) in enumerate([(10,1,P),(1,10,Q)]):
        u=price(v,a,b,proj)
        err=2*F(".000001")*22
        check(F(low[i])+err<u<F(high[i])-err)
# Convexity bounds both costs between the endpoints.
check(F(".044")*F("1.041")/F(".998")<F(".046"))
check(F(".046")<F(".004")*20)
print("loss intervals (.003,.004) (.024,.025) and (.042,.044) (.019,.020)")
# Positive magnitudes of the four cosine and sine coefficients.
for a,b,l,h in [(".487",".489",".697",".700"),(".132",".133",".363",".365"),
                (".511",".513",".714",".717"),(".867",".868",".931",".932")]:
    check(F(l)**2<F(a)<F(b)<F(h)**2)
u,U,v,V,g,G,h,H=map(F,[".697",".700",".363",".365",".714",".717",".931",".932"])
for lo,hi,lo2,hi2 in [
        (2*u+v*v-2*U*V,2*U+V*V-2*u*v,h*h-2*G*H,H*H-2*g*h),
        (-2*V+u*u-2*U*V,-2*v+U*U-2*u*v,g*g-2*G*H,G*G-2*g*h)]:
    check(max(abs(lo),abs(hi))+max(abs(lo2),abs(hi2))<5*F(".32"))
print("traceless basis overlap < .32")
cut=F(".995")
bias=F(".0001")/F(".8")
margin=F(".00325")
check(1-F(".05")*F(".68")/4+bias+margin<=cut)
check(cut+bias+margin<=1-F(".002")*F(".8"))
n=500000
e=2*n*margin**2/F("1.25")**2
term=total=F(1)
for k in range(1,40):
    term*=e/k
    total+=term
check(1/total<F(".0012"))
print("cut .995, total attempts",n,"one-sided error < .0012")

# Original signed law contrast under calibrated pure-base preservation.
det = base["det"]
def solve(a,b):
    denom=det(a)
    return [det([[b[i] if j==k else a[i][j] for j in ix] for i in ix])/denom for k in ix]


check(F(".489")<F(".7")**2)
limits=[("4.3","12.5"),("5.1","12.5"),("24.7",".1"),("25.5",".5")]
for i in ix:
    # A^{-1} e_i, omitting sqrt(A_ii) until taking the final norm.
    dual=solve(A,[int(i==j) for j in ix])
    pair=[[[m[l][k] if i<2 else int(l==k)-m[l][k] for k in ix] for l in ix] for m in (P,Q)]
    trial=solve(base["add"](*pair),dual)
    check(dot(trial,trial)*A[i][i]<100**2)
    for m,bound in zip(pair,limits[i]):
        part=[sum(m[l][k]*trial[k] for k in ix) for l in ix]
        check(dot(part,part)*A[i][i]<(F(bound)-F(".001"))**2)
check(100*F(".000001")*(1+2/F(".30"))<F(".001"))
check(F("3.163")**2>10)
width=sum(F(x) for row in limits for x in row)*F("3.163")/F(".8")
check(width<337)
check((1+F("3.874"))**2>25*F(".95"))
threshold=F("3.933")
marg=F(".025")
check(F("3.874")+337*F(".0001")+marg<threshold<4*F(".998")-337*F(".0001")-marg)
n=500000000
rate=2*n*marg**2/337**2
term=total=F(1)
for k in range(1,40):
    term*=rate/k
    total+=term
check(1/total<F(".0041"))
print("signed-law total range < 337, threshold 3.933, attempts <=",n+16,"one-sided error < .0041")
print("PASS")
