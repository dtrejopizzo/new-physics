# Full-record calculations

Original offline drivers for the [design](../DESIGN.md). Read the analytic record before comparing each program with its [receipt](../experiments/).

Run from the phase directory under Python 3.9.6 with the standard library. Both drivers are deterministic and self-contained. No external source code or device data are executed.

1. [channel.py](channel.py) implements the [nominal channel](../CHANNEL.md), [pairwise upgrade](../PAIR.md) and [three 20-bit controls](../TRIAL.md). It reconstructs the ungrouped measurement from phase 032, uses the phase 033 integrated rows, certifies by rational and integer operations, and prints the verification data and cutoffs' digests. Run `python3 -I -S -B checks/channel.py`. [Search](SEARCH.md) describes selection before certification.
2. [upper.py](upper.py) computes the [separating games](../UPPER.md) from a separate synthesis of the same physical model, cell rounding, exact rational scores and fixed-point spectral quadrature. Run `python3 -I -S -B checks/upper.py`.

## Supplementary comparison of one shared effect

13 December 2026. **NUMERICAL RPA4.** Post-inspection control of [RPA1–3](../PAIR.md). Read the [design](../DESIGN.md), [ROA1](../ORDER.md), [response-state literature](../bibliography/CHANNEL.md) and [034-13 through 034-16](../../../05-meta-and-planning/ROUTES-INDEX.md). The earlier searches covered dependence on the requested measurement. A common effect must have the same marginal even if these particular samplers process the same raw report differently. For a direct test use two projective measurements. The first resolves the orthonormal coordinate axes. The second keeps the first axis and resolves the two circular superpositions of the remaining axes. Both include the first coordinate projection. Check all 8626 rows, all affine coefficients and the conditional weights of the shared effect.

Run from the phase directory. This command reuses the reviewed raw effects and preliminary response states from the integer driver. It calculates the repair and pairwise integral directly with binary64 and pivoted elimination. No random numbers. The printed diagnostic may vary by rounding. This is a finite consistency test, independent of the tensor inequality. It cannot certify the continuous case, optimality or a microscopic mechanism.

```sh
python3 -I -S -B - <<'PY'
import math, runpy
c=runpy.run_path("checks/channel.py")
L=c["L"]
raw,gram=c["setup"]()
T=c["transform"](gram)
R=[c["convert"](t,T) for t in raw]
Y=[[a/L for a in c["oracle"](r)[1]] for r in R]
R=[[x/L for x in t] for t in R]
S=[[x/r[0] for x in r] for r in R]
def dot(a,b):
    return math.fsum(i*j for i,j in zip(a,b))
def solve(A,b):
    M=[t+[v] for t,v in zip(A,b)]
    for j in range(len(M)):
        k=max(range(j,len(M)),key=lambda k:abs(M[k][j]))
        M[k],M[j]=M[j],M[k]
        assert abs(M[j][j])>1e-10
        M[j]=[x/M[j][j] for x in M[j]]
        for k in range(len(M)):
            if j!=k:
                M[k]=[a-M[k][j]*b for a,b in zip(M[k],M[j])]
    return [row[-1] for row in M]
C=list(zip(*R))
A=[[dot(a,b) for b in C] for a in zip(*Y)]
Y=[[.08741578*t for t in solve([a[1:] for a in A],[x-a[0] for x,a in zip(y,A)])] for y in Y]
def coord(a,b,d):
    x=[(abs(a)**2-abs(b)**2)/math.sqrt(2),(1-3*abs(d)**2)/math.sqrt(6)]
    for z in (b*a.conjugate(), d*a.conjugate(), d*b.conjugate()):
        x.extend((math.sqrt(2)*z.real,math.sqrt(2)*z.imag))
    return x
def sample(X):
    K=[[1+3*dot(y,x) for y in Y] for x in X]
    table=[[k/3 for k in t] for t in K]
    for i in range(3):
        for j in range(i):
            products=[a*b for a,b in zip(K[i],K[j])]
            W=[[math.fsum(p*r*s for p,r,s in zip(products,u,v))
                for v in zip(*S)] for u in C]
            diff=[0]+[3*(a-b) for a,b in zip(X[i],X[j])]
            coefficient=solve(W,diff)
            for k,s in enumerate(S):
                t=.0002*products[k]*dot(s,coefficient)/9
                table[i][k]+=t
                table[j][k]-=t
    lo=min(map(min,table))
    row=max(abs(sum(y)-1) for y in zip(*table))
    err=max(abs(dot(t,b)-target) for t,x in zip(table,X)
            for b,target in zip(C,[1/3]+[.08761578*q for q in x]))
    print("minimum, row error, coefficient error",lo,row,err)
    assert lo>0 and max(row,err)<1e-12
    return table[0]
x=coord(1,0,0)
h=1/math.sqrt(2)
p=sample([x,coord(0,1,0),coord(0,0,1)])
q=sample([x,coord(0,h,1j*h),coord(0,h,-1j*h)])
diff=[a-b for a,b in zip(p,q)]
print("largest conditional difference",max(map(abs,diff)))
print("largest integrated coefficient change",max(abs(dot(diff,t)) for t in C))
assert max(map(abs,diff))>1e-5 and max(abs(dot(diff,t)) for t in C)<1e-12
PY
```

Python 3.9.6 gave the following output. No clipping or renormalization was applied.

```text
minimum, row error, coefficient error 4.131401693215982e-05 2.220446049250313e-16 3.469446951953614e-17
minimum, row error, coefficient error 2.995407194973102e-06 4.440892098500626e-16 5.551115123125783e-17
largest conditional difference 0.0036200081216518076
largest integrated coefficient change 9.553657941936011e-18
```

The largest difference is in the conditional probability for one report. Integrating it against the reader leaves a difference below 1e-12 for each affine coefficient. This is permitted under the [stated sampling rule](../PAIR.md). No label or probability beyond this apparatus is inferred.

## Coordinate transfer audit

13 December 2026. Recheck of the conjugation repair in [034-9](../../../05-meta-and-planning/ROUTES-INDEX.md) and the inputs to RPA4. The independent expression here changes a ket from orthonormal coordinates to the packet frame, forms its outer product and evaluates the raw rows. Compare the probabilities of 36 deterministic test preparations to the transfer of the effects in [RCH3](../CHANNEL.md). This is a binary64 debugging control with seed 20261213. It exercises all complex entries and rejection, without furnishing an error guarantee on arbitrary inputs.

```sh
python3 -I -S -B - <<'PY'
import math, random, runpy
c=runpy.run_path("checks/channel.py")
cells,overlaps=c["setup"]()
raw=[[float(x) for x in r] for r in cells]
gram=list(map(float,overlaps))
T=c["transform"](overlaps)
orth=[[x/c["L"] for x in c["convert"](r,T)] for r in cells]
print("shape",len(raw),len(orth))
U=complex(*gram[:2])
W=complex(*gram[2:])
h=math.sqrt(1-abs(U)**2-abs(W)**2)
r2=math.sqrt(2)
r6=math.sqrt(6)
rng=random.Random(20261213)
def dot(a,b):
    return sum(i*j for i,j in zip(a,b))
def densities(vector):
    a,b,c=vector
    v=[1,(abs(a)**2-abs(b)**2)/r2,(1-3*abs(c)**2)/r6]
    for m in [b*a.conjugate(),c*a.conjugate(),c*b.conjugate()]:
        v+=[r2*m.real,r2*m.imag]
    A=a-U*c/h
    B=b-W*c/h
    C=c/h
    d=[1,abs(B)**2]
    for m in [B*A.conjugate(),C*A.conjugate(),C*B.conjugate()]:
        d+=[m.real,m.imag]
    d.insert(4,abs(C)**2)
    return d,v
tv=0
mn=1
norm=0
for k in range(36):
    b=[complex(rng.gauss(0,1),rng.gauss(0,1)) for j in range(3)]
    r=math.sqrt(sum(abs(v)**2 for v in b))
    c,d=densities([z/r for z in b])
    p=[dot(z,c) for z in raw]
    t=[dot(z,d) for z in orth]
    tv=max(tv,.5*math.fsum(abs(x-y) for x,y in zip(p,t)))
    mn=min(mn,*p,*t)
    norm=max(norm,abs(math.fsum(p)-1),abs(math.fsum(t)-1))
print('max TV',tv,'minimum',mn,'max norm error',norm)
assert tv<1e-12 and mn>=-1e-14 and norm<1e-12
PY
```

Python 3.9.6, from the phase directory, returned the following.

```text
shape 8626 8626
max TV 2.8818263127989704e-16 minimum 6.399296041866408e-13 max norm error 2.220446049250313e-16
```
