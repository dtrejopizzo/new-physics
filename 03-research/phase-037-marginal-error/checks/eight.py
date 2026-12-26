"""Eight event witnesses on the three-packet span. Standard library only."""
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import isqrt
from pathlib import Path
from runpy import run_path

def check(condition):
    if not condition:
        raise ArithmeticError("eight event check")

folder = Path(__file__).resolve().parent
source = folder / "spectra.py"
if not source.is_file():
    source = folder.parent.parent / "phase-035-alphabet" / "checks" / "spectra.py"
check(sha256(source.read_bytes()).hexdigest() ==
      "c1c4927f3943fab8715fc0ac09d34f55b1351b0a7a0c16b48d26a0ecafb46981")
acs = run_path(str(source))
Q, PI, cis = (acs[n] for n in ("Q", "PI", "cis"))
masks = (
    "1100001111000011", "0000111100001111",
    "0010100100110011", "0110010110011001",
    "1001010101001011", "0011010110101101",
)
D = 10**9

# Use exact averaged degree-32 weights within each panel.
# The Fourier routine combines adjacent panel endpoints. Undo this here.
weights = acs["weights"](32)
weights[0] /= 2
weights.append(weights[0])
check(weights == weights[::-1] and sum(weights) == 1)
w = [int(Q*x) for x in weights]
bins = [[0]*6 for i in range(16)]
aux = [0]*16
for i in range(256):
    for j in range(33):
        u = Q//20 + Q*(32*i+j)//4096
        a = cis(PI*(u-21*Q//20)//(2*Q))[0]
        aux[i//16] += w[j]*a*a
        t = 2*PI*u//Q
        x = -32*isqrt(u*Q)
        for k, phase in enumerate((t, x, x-t)):
            c, s = cis(phase)
            p = 2*w[j]*a*a
            bins[i//16][2*k] += p*c
            bins[i//16][2*k+1] -= p*s
energy = [[F(sum(v for v, bit in zip(col, mask) if bit == "1"), 128*Q**4)
           for col in zip(*bins)] for mask in masks]
mu = [F(sum(col),128*Q**4) for col in zip(*bins)]
check(max(map(abs,mu)) < F(8,1000))
R = []
for mask,row in zip(masks,energy):
    p = F(sum(v for v, bit in zip(aux, mask) if bit == "1"),128*Q**3)
    c = [x - p*v for x,v in zip(row,mu)]
    R.append([0,c[0],c[1],0,*c[2:]])

# s = pi*(k+t), t in [-1,1]. The measure factor is dt/2.
data = acs["fourier"](False)
for k in (2,-6):
    diag = [sum(F(v,(i+1)*Q**2) for i,v in enumerate(poly) if i%2 == 0)
            for poly in acs["form"](data[k])]
    a,b,c = diag[:3]
    h = [x-a*y for x,y in zip(diag[3:],mu)]
    R.append([b-a,h[0],h[1],c-a,*h[2:]])

numbers = [[round(v*D) for v in row] for row in R]
print("QN1 response rows in units of 1e-9")
for row in numbers:
    print(*row)
B = [[F(x,D) for x in row]+[F(i==j) for j in range(8)]
     for i,row in enumerate(numbers)]
for j in range(8):
    i = next(i for i in range(j,8) if B[i][j])
    B[j],B[i] = B[i],B[j]
    B[j] = [x/B[j][j] for x in B[j]]
    for i in range(8):
        if i != j:
            B[i] = [a-B[i][j]*b for a,b in zip(B[i],B[j])]
I = [row[8:] for row in B]
for i, r in enumerate(numbers):
    for j, x in enumerate(zip(*I)):
        check(sum(a*b for a,b in zip(r,x)) == D*int(i==j))

def frobenius_bound_sq(v):
    c = [v[j] for j in (1,2,4,5,6,7)]
    t = abs(v[0]+v[3])+sum(map(abs,c))/100
    return t*t+v[0]**2+v[3]**2+2*sum(x*x for x in c)
worst = max(frobenius_bound_sq([sum(x*s for x,s in zip(r,signs)) for r in I])
            for signs in product((-1,1), repeat=8))
sq = F(8,3)*F(1005,1000)**2*worst
print("squared trace norm constant <", int(sq)+1)

check(sq < 332)
check(332*(F(439,100000)/F(2,25)+F(8,D))**2 < 1)
print("event rows",len(R),"inverse identities",64,"corners",256)
print("eight reports at 0.08 visibility have worst marginal TV above 0.00439")
