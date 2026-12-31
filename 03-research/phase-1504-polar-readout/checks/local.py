from fractions import Fraction as F
from math import comb
# Normalized symmetric powers. Factor out positive square root of C(d,i)/C(d,j).
def rot(d,i,j):
    # input i successes. l survive. j-l flips from zero.
    return [(d-i-j+2*l,i+j-2*l,(-1)**(i-l)*comb(i,l)*comb(d-i,j-l))
            for l in range(i+1) if 0<=j-l<=d-i]
def inner(a,b):
    out=F(0)
    for i,j,c in a:
        for k,l,v in b:
            assert (i+k)%2==(j+l)%2==0
            r,s=(i+k)//2,(j+l)//2
            assert r+s<=4
            for h in range(r+1):
                for f in range(s+1):
                    n=h+f
                    if n%2:continue
                    moment=F(5,9)*F(3,5)**(n//2) if n else F(1)
                    out+=F(c*v*comb(r,h)*comb(s,f)*(-1)**f,2**(r+s))*moment
    return out
tests=0
for m in range(5):
    for j in range(m+1):
        for k in range(m+1):
            B=[]
            for r in range(min(j,k,m-j,m-k)+1):
                d=m-2*r
                A=rot(d,j-r,k-r)
                assert inner(A,A)*F(comb(d,j-r),comb(d,k-r))==F(1,d+1)
                assert all(inner(A,b)==0 for b in B)
                tests+=1+len(B)
                B.append(A)
print('Gram entries',tests)
for K in range(5):
    assert (K%3==2)==(K==2)
    assert (K%5==0)==(K==0)
p=F(comb(4,2),16)
assert 1-1/(2*p)==-F(1,3)
assert 2*(1+F(1,3))*p==1
print('predicate and phase checks passed')
# Two nodes: actual norms may vanish, and completeness is summed across final weights.
def two(a,b):
    out=F(0)
    for i,j,c in a:
        for k,l,v in b:
            assert (i+k)%2==(j+l)%2==0
            r,s=(i+k)//2,(j+l)//2
            for h in range(r+1):
                for f in range(s+1):
                    if (h+f)%2==0:
                        out+=F(c*v*comb(r,h)*comb(s,f)*(-1)**f,2**(r+s)*3**((h+f)//2))
    return out
for m in range(5):
    for j in range(m+1):
        sums=[F(0) for r in range(min(j,m-j)+1)]
        for k in range(m+1):
            B=[]
            for r in range(min(j,k,m-j,m-k)+1):
                d=m-2*r
                A=rot(d,j-r,k-r)
                assert all(two(A,b)==0 for b in B)
                norm=two(A,A)*F(comb(d,j-r),comb(d,k-r))
                assert norm>=0
                sums[r]+=norm
                if norm:B.append(A)
            assert len(B)<=2
        assert all(t==1 for t in sums)
print('two branches: orthogonality and total probability passed')
