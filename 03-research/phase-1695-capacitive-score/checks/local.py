from itertools import product
from math import isqrt
from fractions import Fraction as F
# Creation order S0,S1,lost0,lost1,E0,E1. Omit common amplitude 1/sqrt(8).
B=[[[0]*8 for lost in range(4)] for source in range(2)]
for i,e,l,k in product(range(2),repeat=4):
    a,b=i+2*l,e+2*k
    if a==b: continue
    mask=(1<<a)|(1<<b)
    B[i][mask>>2][2*(mask%4)+e]+=(-1)**(k+(a>b))
def mat(f):
    return [[f(i,j) for j in range(8)] for i in range(8)]
def mul(a,b):
    return mat(lambda i,j:sum(a[i][k]*b[k][j] for k in range(8)))
def rho(P):
    return mat(lambda i,j:sum(P[a][b]*B[a][k][i]*B[b][k][j]
        for a,b,k in product(range(2),range(2),range(4))))
R=rho([[1,0],[0,1]])
assert sum(R[i][i] for i in range(8))==16
for label,v in [('X',1),('Y',1j)]:
    P=[[0,v.conjugate()],[v,0]]
    D=rho(P)
    T=mat(lambda i,j:0)
    for j in range(8):
        s,e=divmod(j,2)
        T[j^1][j]=-(1 if s in (1,2) else 5)*P[e][1-e]
        if s in (1,2):
            T[j^6][j]=4*P[2-s][s-1]
    A,C=mul(T,R),mul(R,T)
    assert mat(lambda i,j:A[i][j]+C[i][j])==mat(lambda i,j:10*D[i][j])
    V=mul(T,A)
    assert sum(V[i][i] for i in range(8))==240
    print(label,"64 score entries passed, energy",F(240,16*25))
# occupation pairs and signs of repulsive phase
for m,a,b,sgn in product(range(2),range(2),range(2),[-1,1]):
    selected=(a,b)[m^(sgn<0)]
    assert 2*selected==a+b+sgn*(-1)**m*(a-b)
print("16 contact identities passed")
# d(a) in ps, a expressed in multiples of pi
scale=10**6
def ticks(a):
    assert a<=F(1,2)
    return isqrt(int(800*a*scale**2))
lo=160*scale+8*ticks(F(1,4))+2*sum(ticks(F(k,20)) for k in [4,3,2])
print("serial micro-ps bounds",lo,lo+14)
