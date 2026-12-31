# Exact Gaussian integer example with a non-real product phase.
def adj(a):
    return [[z.conjugate() for z in r] for r in zip(*a)]
def mul(a,b):
    return [[sum(x*y for x,y in zip(r,c)) for c in zip(*b)] for r in a]
def scale(z,a):
    return [[z*x for x in r] for r in a]
def sub(a,b):
    return [[x-y for x,y in zip(r,s)] for r,s in zip(a,b)]
Z = [[1,0],[0,-1]]
X = [[0,1],[1,0]]
Y = [[0,-1j],[1j,0]]
for A in [1,1j,-1,-1j]:
    for D in [1,1j,-1,-1j]:
        B,C = scale(2j*A,Z),scale(3j*D,X)
        cross = sub(mul(adj(C),adj(B)),mul(adj(B),adj(C)))
        assert cross == scale(12j*(A*D).conjugate(),Y)
        correction = mul(adj(C),scale(-1,adj(cross)))
        assert correction == scale(36j*A,Z)
print('16 phase pairs: complementary projection sign and constructive Z term verified')
