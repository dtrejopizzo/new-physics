"""Reconstructed from GRAPH.md AP1827V-W and WEDGE.md AP1827M."""
from fractions import Fraction as F
n,N=201,301
p=3*n-2*N
B=N-n
assert p==1 and F(p,n)<F(1,200)
r=n+p
k=4*n-r
flags=2*n-r
assert r+4*B==k==2*N and flags==2*B and k-flags>=2*B
D=F(2*n,1000**2)
ell=F(1,50**2)
eta=F(4,5)
g=F(4,15)
delta=F(4,10001)
W=delta**2*(F(71,25)**2+F(17,2)*delta)/16
costs=(F(17,10)*D,F(8,3)**2*g*ell,eta**2*B*W)
limits=[F(i,1000) for i in (27,28,3)]
assert all(0<x<y*y for x,y in zip(costs,limits))
ideal=eta**2*5*n/6-4*g*p/3+F(4,9)*F(46,125)*p
margin=eta**2*2*N*5/18-ideal
assert margin==F(16*p,1125) and margin-sum(limits)**2>F(1,100)
print('active missed, retained, pure flags',r,k,flags)
print('squared error costs',*costs)
print('strict unnormalized deficit above',margin-sum(limits)**2)
