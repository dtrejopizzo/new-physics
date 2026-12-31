from fractions import Fraction as F
from math import comb
# Gaussian rationals: coefficient (x+i y)/2 in each pure-input density
states=[(2,0,0,0),(0,2,0,0),(1,1,1,0),(1,1,-1,0),(1,1,0,-1),(1,1,0,1)]
def transfer(r,k):
    # write rail k, discard spin, read on zero: phase (-i)^xor i^input
    a,b,x,y=r
    phase=[(-(k^i)+i)%4 for i in range(2)]
    for _ in range((phase[0]-phase[1])%4):
        x,y=-y,x
    return a,b,x,y
def overlap(r,s):
    return F(r[0]*s[0]+r[1]*s[1]+2*(r[2]*s[2]+r[3]*s[3]),4)
scores=[]
for r in states:
    scores.append(sum(w*overlap(r,transfer(r,k)) for k,w in enumerate([F(1,2),F(2,5)]))+F(1,10)*overlap(r,states[0]))
print('six scores',*[str(s) for s in scores])
assert sum(scores)/6==F(41,60)
gap=F(27,40)-F(2,3)-F(1,500)
assert gap==F(41,60)-F(27,40)-F(1,500)
assert 2*100000*gap**2>8
assert sum(F(8**i,1) / __import__('math').factorial(i) for i in range(24))>2500
print('tail exponent',2*100000*gap**2)
for m in range(1,20,2):
    p=F(9,10)
    odd=sum(comb(m,k)*p**k*(1-p)**(m-k) for k in range(1,m+1,2))
    assert odd==(1-(1-2*p)**m)/2>F(1,2)
    # phases of X^m Y^m versus Y^m X^m on every Dicke count
    for j in range(m+1):
        assert (m+2*j-(m+2*(m-j)))%4==2
print('odd sectors through 19 OK')
