from fractions import Fraction as Q
from math import prod
t,d,h=Q(9,10),Q(3,40),Q(1,250)
m=(Q(1,20)-h)/d
L,U,V=(3,12),(5,10),(9,6)
def sign(i):
    return int(i in U)-int(i in V)
def bit(i,j):
    return (i>>j)&1
def law(x):
    out=[Q(0)]*16
    for w in range(16):
        prob=prod(m if bit(w,j) else 1-m for j in range(4))+x*sign(w)
        assert prob>0
        for a in L:
            r=[t*bit(a,j)+h+d*bit(w,j) for j in range(4)]
            for z in range(16):
                out[z]+=prob*prod(r[j] if bit(z,j) else 1-r[j] for j in range(4))/2
    assert sum(out)==1
    for j in range(4):
        assert sum(out[z]*bit(z,j) for z in range(16))==Q(1,2)
    return out
a,b=Q(19,20)**2,Q(1,20)**2
base=law(0)
for x in [Q(-1,100),Q(0),Q(1,100)]:
    out=law(x)
    assert all(out[z]==base[z]+x*d*d*sign(z) for z in range(16))
    for pair,mass in zip((L,U,V),(a*a+b*b,2*(a*b+x*d*d),2*(a*b-x*d*d))):
        assert all(out[z]==mass/2 for z in pair)
w=(a+b)**2
delta=2*x*d*d
ref=t**4/w
best=t**4/(w-delta)
robust=(best+t**4/(w+delta))/2
assert best>robust>ref
print("48 word probabilities checked")
print("known sign relative Fisher gain",best/ref-1)
print("unknown sign relative Fisher gain",robust/ref-1)
