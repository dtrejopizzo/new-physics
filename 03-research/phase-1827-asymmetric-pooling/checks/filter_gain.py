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
        t=t0/W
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
assert odd+even>F(1896,100000)
p=F(1,5)
f=F(3,10)
H=f*f*(1-p)**2+p*p
W=f*f*(F(1,5)**2+F(3,5)**2)+p*p
t=2*f*q*q*p*F(3,5)/W
assert 2*t*l>b
normal=0
for w,L,U in [(u,l,h),(m,a,b)]:
    for wt,cost,vis in [(W,H,t),(F(6,25),F(8,25),F(1))]:
        net=wt*gain(L,vis)-cost*U**2
        assert net>0
        normal+=(w-eps)*net/(2*C)
print('normal limiting lower ppm:',normal*10**6//1)
width=512
err=eta*F(22,7)**4/(3*width**2)
z=(F(3464,10000)-err)**2
d=(p+err)*(eta-p-err)-z
e=1-eta+d
wl=f*f*((1-eta)**2+(eta-p-err-d)**2)+(p-err-d)**2
wu=f*f*(e**2+(eta-p+err)**2)+(p+err)**2+d*d
finite=0
for wt,cost,vis in [(wl,f*f*(1-p+err)**2+(p+err)**2,2*f*q*q*z/wu),
                    (2*z,2*(p+err)*(1-p+err),z/(z+2*d*e))]:
    assert 2*vis*l>b
    for w,L,U in [(u,l,h),(m,a,b)]:
        if wt==wl and w==m:continue
        net=wt*gain(L,vis)-cost*U**2
        assert net>0
        finite+=(w-eps)*net/(2*C)
print('normal width 512 lower ppm:',finite*10**6//1)
