from fractions import Fraction as F
eta=F(4,5)
tau=eta*(1-F(1,10**7))
eps=F(4,10**6)
assert 6*eta*F(1,10**7)/(1-tau)<eps
m=tau**2/2
u=tau-m
def slope(w):
    return (m-eps)/(w+eps),(m+eps)/(w-eps)
l,h=slope(u)
a,b=slope(m)
# informative mass, first moment and second moment
r=tau-2*eps
s=tau+2*eps
j=2*(m-eps)
k=2*(m+eps)
B=(m-eps)*a*a+(u-eps)*l*l
C=(m+eps)*b*b+(u+eps)*h*h
assert 2*l>b and 2*a>h
def gain(L,t,high=False):
    if high:
        return (1-r/3)*(t*L)**2+F(4,3)*t*L*k-B/3
    return (1-s/3)*(t*L)**2+F(4,3)*t*L*j-C/3
x=F(9,40)
p=eta*x
z=eta**2*x*(1-x)
b0=eta*(1-eta)*x
A=(1-2*p+eta*p)**2+b0**2
D=(eta*p)**2+b0**2
f=F(217,1000)
M=128
v=[min(i,M-i) for i in range(M+1)]
q=F(sum(i*j for i,j in zip(v,v[1:])),sum(i*i for i in v))
odd=even=0
for w,L,U in [(u,l,h),(m,a,b)]:
    for o in (True,False):
        W,H,t0=(2*z+4*b0**2,2*p*(1-p),2*z) if o else (f*f*A+D,f*f*(1-p)**2+p*p,2*f*z*q*q)
        t=F(99,100)*t0/W
        assert 2*t*l>b and 2*l>b*t
        assert gain(L,t)>0
        if o:
            assert W*gain(L,t)>H*U**2
            odd+=(w-eps)*(W*gain(L,t)-H*U**2)/(2*C)
        else:
            val=W*gain(L,t)-H*U**2
            assert val>0
            even+=(w-eps)*val/(2*C)
print('lower ppm odd, even, combined:',*(v*10**6//1 for v in (odd,even,odd+even)))
delta=(4*k*k-2*r*B)/(6*B)
cost=1+3*(1+k*k/B)
for period in (F(2),F(12)):
    Z=eta**2/(4*F(314,100)**2*(period**2-1))
    assert Z<F(9,1000)
    # d >= .06 implies de >= .06(.2-.25*.06) or .64*.04
    assert min(F(6,100)*F(185,1000),eta**2*(1-eta)**2)>Z
    cap=2*Z*delta+(Z/F(185,1000))**2*cost
    assert cap<odd+even
    print('period',period,'upper ppm',1+cap*10**6//1)
