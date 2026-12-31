from fractions import Fraction as F
k=F(25,199)
n=100000
r=2*F(3,4)**2/(1+k/2)
b=F(7,10)
moment=2*b*b*(F(1,3)-F(2,10))
lower=4/(n*F(4,199)*(1+k*k*moment/(1-2*k*k*b*b))+20/b**2)
assert F(199,n)/r==F(47,25000)<F(194,100000)<lower
print('rotated upper',F(199,n)/r,'passive lower',lower)
def R(a,b,c):return ((a+b)**2/(1+k*c)+(a-b)**2/(1-k*c))/2
x=F(3,4);z=F(1,2)
assert R(x,x,z)==r and R(x,z,x)<1
s=F(2,3)
assert R(s,s,s)<1
print('equal mass ratios',R(x,z,x),r,R(s,s,s))
l,h=F(0),F(1,2)
for _ in range(32):
    m=(l+h)/2
    u=(1+4*m)/3
    if R(u,u,u)>1:h=m
    else:l=m
print('critical distance outward millionths',l*10**6//1,-(-h*10**6//1))
# Enumerate signed-axis incidence ignoring signs. Binary Pauli label (X,Z).
from itertools import product,permutations
axes=(1,2,3)
def rotate(i,p):return p[i-1] if i else 0
counts={}
for i,j,p,q in product(axes,axes,permutations(axes),permutations(axes)):
    labels=[]
    for a,b in [(i,0),(0,j),(i,j)]:
        labels.append((rotate(a^(2*(b&1)),p),rotate(b^(2*(a&1)),q)))
    L=sum(a and bool(b) for a,b in labels)
    T=sum(bool(a&1 and b&1) for a,b in labels)
    D=int((2,2) in labels)
    assert (L,T,D) in ((1,0,0),(1,0,1),(1,1,0),(3,1,0),(3,2,1))
    key=(L,T,D)
    counts[key]=counts.get(key,0)+1
print('axis patterns',sorted(counts.items()))

