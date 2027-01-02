"""Four-mode Fock control. Orthogonal global pairs and matched restrictions."""
from fractions import Fraction as F
def lower(v,k):
    w=[F(0)]*16
    for i,x in enumerate(v):
        if i>>k&1:w[i^(1<<k)]=x*(-1)**bin(i%2**k).count('1')
    return w
def dot(v,w):return sum(x*y for x,y in zip(v,w))
def local(v,k):
    return [(x-y)/2 for x,y in zip(lower(v,k),lower(v,k+2))]
for t in [F(0),F(1,9),F(1,3),F(1)]:
    c,s=(1-t*t)/(1+t*t),2*t/(1+t*t)
    for phase in [-1,1]:
        # bit order e1,e2,h1,h2 with h modes occupied in reference
        v=[F(0)]*16
        v[0],v[3],v[12],v[15]=phase*c*s,phase*s*s,c*c,c*s
        assert dot(v,v)==1
        n=[dot(lower(v,k),lower(v,k)) for k in range(4)]
        assert n==[s*s,s*s,c*c,c*c] and sum(n)==2
        for i in range(2):
            for j in range(2):
                assert dot(local(v,i),local(v,j))==F(i==j,4)
        assert dot(v,local(local(v,0),1))==c*s*(1+phase)/4
        assert n[0]+3*n[1]+2*(1-n[2])+5*(1-n[3])==11*s*s
print('8 exact Fock controls: common normal block, aligned/cancelled pairing, charge, energy')
