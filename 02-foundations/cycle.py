"""Exact phase and leakage checks, including finite Choi certificate samples."""
from contextlib import redirect_stdout
from fractions import Fraction as F
from hashlib import sha256
from io import StringIO
from pathlib import Path
from runpy import run_path


def check(ok):
    if not ok:
        raise ArithmeticError("phase cycle")


path = Path(__file__).with_name("weak.py")
check(sha256(path.read_bytes()).hexdigest() ==
      "3f7c73755438e833b28faef30534f1270098d44d3c7653085efa7027bfefc50a")
with redirect_stdout(StringIO()):
    lib = run_path(str(path))
A, P, Q, solve, dot, add = [lib[k] for k in ("A", "P", "Q", "solve", "dot")] + [lib["base"]["add"]]
ix = range(4)
arrays = [[], []]
for i in ix:
    dual = solve(A, [int(i == j) for j in ix])
    mats = [[[m[l][k] if i < 2 else int(l == k)-m[l][k] for k in ix]
             for l in ix] for m in (P, Q)]
    trial = solve(add(*mats), dual)
    for acc, m in zip(arrays, mats):
        acc.append([sum(m[l][k]*trial[k] for k in ix) for l in ix])
for rows, cap in zip(arrays, ("10.2", "10.9")):
    # Only within-pair real scalar products survive. Dual normalization cancels.
    value = 5*sum(A[i][j]*dot(rows[i],rows[j]) for i in ix for j in ix if i//2 == j//2)
    check(0 < value < (F(cap)-F(".009"))**2)
check(5*16*F(".001")**2 < F(".009")**2)
check(F("10.2")+F("10.9") == F("21.1"))
print("uncycled leakage coefficient below 21.1")
# Three phase twirl retains precisely equal coherence orders.
for r in (-1,0,1):
    for s in (-1,0,1):
        check(((r-s)%3 == 0) == (r == s))
print("three phase difference classes separated")


def certificate(ls):
    s = sum(ls)
    if s == 0:
        return
    if s <= F(1,3):
        delta = max(max(ls),s*s/(1-2*s))
        p, v = s, delta
        y = [l*(1+s/delta) for l in ls]
        y[0] += 1-s-sum(y)
        j = [a-l*l/delta for a,l in zip(y,ls)]
        rank_one_base = v
    elif s <= 1:
        delta = 4*s-1
        p = v = s
        y = [2*l for l in ls]
        j = [a-l*l/s for a,l in zip(y,ls)]
        rank_one_base = v
    else:
        p, v = F(1), s
        delta = (1+s)**2-1
        y = [(1+s)*l for l in ls]
        j = [l*l for l in ls]
        rank_one_base = p
    t = p+v+sum(y)
    check(t == 1+delta)
    check(rank_one_base/(p+v)+sum(l*l/(rank_one_base*a) for l,a in zip(ls,y) if a) <= 1)
    check(all(0 <= x <= 1 and 0 <= a-x <= delta for a,x in zip([p+v]+y,[p]+j)))
    check(p >= max(ls)**2 and v >= max(ls)**2/delta)


from itertools import combinations_with_replacement
count = 0
for row in combinations_with_replacement(range(13), 4):
    certificate([F(l,12) for l in row])
    count += 1
check(count == 1820)
print("sampled Choi completions",count,"including zero, boundary and singular cases")
check((1+4*F(".998"))**2/25 == F(".99680256"))
check(F("3.874")+F("21.1")*F(".001")+F(".0337")+F(".014") < F("3.944"))
check(F("3.944")+F(".0337")+F(".014") < F("3.992"))
for exponent, cap in [(2*1600000000*F(".014")**2/337**2,F(".0041")),(F(6),F(".0025"))]:
    term=total=F(1)
    for j in range(1,40):
        term*=exponent/j
        total+=term
    check(1/total < cap)
print("guarded cut 3.944, signal risk < .0041, missed leakage < .0025")
print("PASS")
