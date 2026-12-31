from fractions import Fraction as F
# modes b0,b1,d0,d1. Scaled mixture denominator six.
def remove(vec,i,j,x):
    out={}
    for state,v in vec.items():
        for k,r in [(i,1),(j,x)]:
            bit=1<<k
            if state&bit:
                key=state^bit
                out[key]=out.get(key,0)+v*r*(-1)**(bin(state&(bit-1)).count("1"))
    return out
def norm(v):
    return sum(x*x for x in v.values())
pure=[{3:1,12:-1},{1:1},{2:1},{13:1},{14:1}]
assert sum(map(norm,pure))==6
for i in range(101):
    x=F(i,100)
    A=F(1,2)
    w=A*x*x
    z=A-w
    one=[remove(v,0,2,x) for v in pure]
    assert A*sum(map(norm,one))/6==(1-z)/2
    D=A*A*sum(norm(remove(v,1,3,x)) for v in one)/6
    assert D==A*A/6+w*w/2
    assert 1-2*(z*(1-z)/2+D)==F(2,3)
for i in range(201):
    S=F(i,10000)
    L=F(3,4)
    M=(1+L)**2*(1-S)**2/(4*(1-2*S)**2)
    B=M/(2*L)
    c=F(1,2)-(F(2,3)-B)/(2*(1-B)**2)
    assert 0<=c<=F(1,2)
    assert B+2*(1-B)**2*(F(1,2)-c)==F(2,3)
print('101 CAR contractions and 201 high-capture matches OK')
