from fractions import Fraction as F
def dot(a,b):
    return sum(x*y for x,y in zip(a,b))
def add(a,b):
    return tuple(x+y for x,y in zip(a,b))
def scale(c,a):
    return tuple(c*x for x in a)
for i in range(-8,9):
    for j in range(-8,9):
        x,y=F(i,72),F(j,72)
        a,b,v=(x,-y),(y,x),(-y,x)
        r2=x*x+y*y
        assert r2<F(1,36)
        assert dot(a,b)==0 and dot(a,a)==dot(b,b)==dot(v,v)==r2
        if r2:
            H=lambda u:scale(dot(a,u)/r2,v)
            assert H(a)==v and H(b)==(0,0)
            assert add(v,H(scale(-1,a)))==(0,0)
print('289 disk points, 288 directional corrections')
for k in range(1,64):
    n=k**4
    h=F(1,k)
    assert n*h*h==k*k and 1/(n*h**4)==1
    assert n*n*F(1,n**6)/h**12<=1
print('63 fourth-root balances')
