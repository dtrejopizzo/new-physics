"""Two-site and three-site arithmetic, then a constructive test of LS4."""
from fractions import Fraction as F
from math import sqrt


def check(test):
    if not test:
        raise ArithmeticError("separation check")


def scalar():
    p, lam = F(399, 400), F(1, 4)
    loss = 1-p*p
    check(loss < F(".005"))
    for d in (F(0), F(".0005")):
        value = p*(loss+d)**2/(loss+d-lam*(1-p))-d
        check(value > F(".005")+d)
        print("matched independent loss, slack", d, "shallow %.10f" % float(value))
    print("local filter shallow %.10f" % float(loss))

    # f(y) = g(y) after subtracting the common terms, comparing nonnegative
    # radicals sqrt(y(1-y)/2) and sqrt(3)/16+sqrt(3(y-3/16)/16).
    a, b = F(1, 2), F(3, 4)
    for _ in range(65):
        y = (a+b)/2
        u, v, w = y*(1-y)/2, F(3, 256), F(3, 16)*(y-F(3, 16))
        if u-v-w > 0 and (u-v-w)**2 > 4*v*w:
            a = y
        else:
            b = y
    # Both evaluations of the increasing branch are bracketed rationally.
    for y, bound, lower in ((a,F(".00842867"),True),(b,F(".00842869"),False)):
        margin = F(3,16)+y/4-bound
        check(margin > 0 and (margin**2 > F(3,8)*y*(1-y)) == lower)
    print("trimer optimum center %.10f, rejection in (.00842867,.00842869)" % float(a))
    check(F(3,4)*F(".2495")+F(".125")-F(".30619") > F(".0059"))
    check(F(".30619")**2 > F(3,32))
    check(F(".4325")**2 < F(3,4)*F(".2495") and F(".3536")**2 > F(".125"))
    check((F(".4325")-F(".3536"))**2 > F(".0062"))


def inner(u,v):
    return sum(x.conjugate()*y for x,y in zip(u,v))


def basis(n,k):
    return [complex(i==k) for i in range(n)]


def extend(n, vectors, used=()):
    ans = list(used)
    for v in vectors:
        for _ in range(2):
            for u in ans:
                a = inner(u,v)
                v = [y-a*x for x,y in zip(u,v)]
        size = sqrt(max(0., inner(v,v).real))
        if size > 1.e-11:
            ans.append([x/size for x in v])
    return ans


def chol(E):
    # E = T* T. Strict zeros on the two forced scalar singular pivots.
    n = len(E)
    T = [[0j]*n for _ in E]
    for i in range(n):
        for j in range(i,n):
            a = E[i][j]-sum(T[t][i].conjugate()*T[t][j] for t in range(i))
            if i == j:
                check(a.real >= 0 and abs(a.imag) < 1.e-13)
                T[i][j] = sqrt(a.real)
            elif T[i][i]:
                T[i][j] = a/T[i][i]
            else:
                check(a == 0)
    return T


def mesh(cols, offset, U):
    # U given by columns. Compile adjacencies, then replay the inverse elimination.
    n = len(U)
    rows = [list(x) for x in zip(*U)]
    ops = []
    for j in range(n):
        for i in range(n-1,j,-1):
            x, y = rows[i-1][j], rows[i][j]
            r = sqrt(abs(x)**2+abs(y)**2)
            if not r:
                continue
            a,b = x/r,y/r
            ops.append((n-i+2*j,i,a,b))
            s,t = rows[i-1:i+1]
            rows[i-1] = [a.conjugate()*u+b.conjugate()*v for u,v in zip(s,t)]
            rows[i] = [-b*u+a*v for u,v in zip(s,t)]
    for v in cols:
        for j in range(n):
            v[offset+j] *= rows[j][j]
    prev, occupied = None, set()
    for layer,i,a,b in sorted(ops, key=lambda op: -op[0]):
        if layer != prev:
            occupied = set()
            prev = layer
        check(i not in occupied and i-1 not in occupied)
        occupied.update((i-1,i))
        for v in cols:
            k = offset+i
            s,t = v[k-1:k+1]
            v[k-1],v[k] = a*s-b.conjugate()*t,b*s+a.conjugate()*t


def replay(m,k,L):
    n = m*L
    # Complex banded effect with a zero eigenvalue and a unit eigenvalue.
    V = [basis(n,0), [0j]*n]
    for i in range(2,n):
        V.append([complex(2+(i+j)%3, (i-2*j)%4-2)/(8*m*(k+1))
                  if 2 <= j <= i and i//m-j//m <= k else 0j for j in range(n)])
    E = [[inner(a,b) for b in V] for a in V]
    A = chol(E)
    B = chol([[(i==j)-x for j,x in enumerate(row)] for i,row in enumerate(E)])
    path = [(c,r) for c in range(L) for r in
            (range(2*m) if c%2==0 else reversed(range(2*m)))]
    check(all(abs(a-c)+abs(b-d)==1 for (a,b),(c,d) in zip(path,path[1:])))
    index = [path.index(divmod(t,m)) for t in range(n)]
    V = [basis(2*n,i) for i in index]
    W = [[(A if r<m else B)[c*m+r%m][j] for c,r in path] for j in range(n)]
    cells = [(i,min(n,i+m*k)) for i in range(0,n,m*k)]
    rotations = []
    for t,(i,j) in enumerate(cells):
        size = 2*(j-i)
        first = [a-2*i for a in index[i:j]]
        order = first+[a for a in range(size) if a not in first]
        mesh(V,2*i,[basis(size,order.index(a)) for a in range(size)])
        own = extend(size,[v[2*i:2*j] for v in W[i:j]])
        both = extend(size,[v[2*i:2*j] for v in W[j:j+m*k]],own)
        all_cols = extend(size,[basis(size,z) for z in range(size)],both)
        check(len(own)<=j-i and len(both)-len(own)<=j-i and len(all_cols)==size)
        right = both[len(own):]
        spare = all_cols[len(both):]
        pad = j-i-len(own)
        rotations.append(own+spare[:pad]+right+spare[pad:])
    Z = [[inner(col,v[2*i:2*j]) for (i,j),rot in zip(cells,rotations)
          for col in rot] for v in W]
    for t,(i,j) in enumerate(cells):
        left = cells[t-1][0] if t else i
        offset = left+i
        length = i+j-offset
        target = [v[offset:i+j] for v in Z[i:j]]
        full = extend(length,[basis(length,z) for z in range(length)],target)
        mesh(V,offset,full[j-i:]+target)
    for (i,j),rot in zip(cells,rotations):
        mesh(V,2*i,rot)
    check(max(abs(a-b) for u,v in zip(V,W) for a,b in zip(u,v))<1.e-11)
    print("rails",m,"band",k,"columns",L,"max entry error < 1e-11")


scalar()
for parameters in ((1,1,7),(2,2,7),(2,3,11),(3,2,9)):
    replay(*parameters)
