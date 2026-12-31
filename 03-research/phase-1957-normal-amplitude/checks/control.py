from fractions import Fraction as Q

def log_bounds(x):
    s=2*sum(x**n/n for n in range(1,80,2))
    return s,s+2*x**81/(81*(1-x*x))

a,b=log_bounds(Q(1,3))
c,d=log_bounds(Q(1,2))
# j(1/2)=3 log(3)/4 - log(2)
l=Q(1,21)
for ratio in (Q(21,5)*(3*c/4-b)/b,Q(21,5)*(3*d/4-a)/a):
    r=1-ratio
    assert 0<r<1
    m=l/(l+r)
    prior=r/(l+r)
    w=1-l*r/(l+r)
    assert 1-(1-m)*l==1-m*r==w
    assert 1-prior*l==1-(1-prior)*r==w
    print("floor in millionths",w*10**6//1,"to",w*10**6//1+1)
for n in (0,1,4,16,64):
    f=lambda z: sum(z**(2*i+2)/((i+1)*(2*i+1)) for i in range(n+1))
    assert 0<2*a-f(Q(1))<2*b-f(Q(1))<=Q(1,2*(n+1))
    for j in range(-5,6):
        x=Q(j,5)
        slope=sum(2*x**(2*i+1)/(2*i+1) for i in range(n+1))
        for z in (Q(-1),Q(0),Q(1)):
            assert f(x)+(z-x)*slope<=f(z)
print("165 tangent checks passed")
