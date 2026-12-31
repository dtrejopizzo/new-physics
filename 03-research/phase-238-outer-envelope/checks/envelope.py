# Integer matrices encode real scalar and complex Pauli coefficients.
# Binary64 is exact here: entries <= 12, Gram differences <= 1152,
# fourth powers bounded entrywise by 64 * 1152**4 < 2**53.
def adj(a):
    return [[x.conjugate() for x in row] for row in zip(*a)]
def mul(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
def sub(a,b):
    return [[x-y for x,y in zip(row,col)] for row,col in zip(a,b)]
def tr(a):
    return sum(row[i] for i,row in enumerate(a))
def gram(a,b):
    t = [r+s for r,s in zip(a,adj(b))]
    return mul(adj(t),t)
def pauli(c,t,v):
    x,y,z = v
    return [[c+t*z,t*(x-1j*y)],[t*(x+1j*y),c-t*z]]
count = 0
for n in [(1,0,0),(0,1,0),(1,1,1)]:
    for q in [(1,0,0),(0,0,1),(1,-1,1)]:
        for u in [1,1j,1+2j]:
            for v in [0,1j,2-1j]:
                B,C = pauli(2+1j,u,n),pauli(1-2j,v,q)
                M = sub(gram(C,B),gram(B,C))
                D = sub(mul(adj(C),C),mul(adj(B),B))
                d = tr(D)/2
                r2 = tr(mul(D,D))/2-d*d
                cross = sum(x*x for x in n)*sum(x*x for x in q)-sum(x*y for x,y in zip(n,q))**2
                z2 = d*d+4*(u*u.conjugate())*(v*v.conjugate())*cross
                M2 = mul(M,M)
                assert tr(M)==tr(mul(M2,M))==0
                assert tr(M2)==4*(r2+z2)
                assert tr(mul(M2,M2))==4*(r2*r2+6*r2*z2+z2*z2)
                count += 1
print(count,'exact four-moment spectral checks')
