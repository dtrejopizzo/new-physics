from fractions import Fraction as Q
g=Q(419,517)
assert Q(11,5)**2*Q(15,4)<25
assert Q(25,32)*16<13
assert 26/(1-g)+2<140
assert 16+Q(284,127)<20
assert (1+Q(127,128))/(1-Q(127,128))==255
for i in range(-40,41):
    for j in range(-10,11):
        assert abs(max(-10,min(10,i))-j)<=abs(i-j)

def plus(*ms):
    return tuple(map(sum,zip(*ms)))
def scale(m,k):
    return tuple(k*x for x in m)
def mul(a,b,*rest):
    c=tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2))
            for i in range(2) for j in range(2))
    return mul(c,*rest) if rest else c
def inv(m):
    a,b,c,d=m
    return scale((d,-b,-c,a),Q(1)/(a*d-b*c))
I=(1,0,0,1)
T=scale((1,0,0,-1),Q(1,8))
B=scale((0,1,1,0),Q(1,9))
D=plus(B,scale(T,-1))
assert mul(T,B)!=mul(B,T)
for sign in (-1,1):
    for j in range(51):
        m=scale(I,1+Q(j,25))
        S=inv(plus(m,scale(B,sign)))
        R=inv(plus(m,scale(T,sign)))
        assert S==plus(R,scale(mul(R,D,R),-sign),mul(R,D,S,D,R))
print("1701 clipping pairs, 102 noncommuting resolvent identities and scalar margins passed")
