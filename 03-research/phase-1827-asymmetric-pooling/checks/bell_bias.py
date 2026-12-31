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
def certify(i,n):
    x,y=F(i,n),F(i+1,n)
    def components(t):
        return (1-F(24,25)*t)**2+(F(4,25)*t)**2, F(272,625)*t*t
    A,D=components(x)
    E,G=components(y)
    lo,hi=E+D,A+G
    H=F(1,2)+2*max(0,eta*x-F(1,2),F(1,2)-eta*y)**2
    U,V=4*(1-x),4*(1-y)
    aa,al=U*U/(1+U*U),V*V/(1+V*V)
    Z=eta**2*y*(1-x)/lo
    bounds=[(E/hi,A/lo),(D/hi,G/lo)]
    def upper(L,R):
        vals=[]
        for j0 in range(32):
            t=F(j0,32)
            loss=0
            for v,w in bounds:
                num=max(0,2*v*al+L*L-2*(t+F(1,32))*Z*R)
                loss+=2*v*v*num/(w*(1+w)+A*G/lo**2*(1-t*t))
            vals.append(2*aa+R*R-loss)
        return max(vals)
    for v,w in [(l,h),(a,b)]:
        total=(1-r)*4*Z**2
        for weight,L,R in [(m,a,b),(u,l,h)]:
            total+=(weight+eps)*upper(L/w,R/v)
        if hi*total>=H:return False
    return True
def run(i,n):
    if certify(i,n):return 1
    assert n<16384,(i,n)
    return run(2*i,2*n)+run(2*i+1,2*n)
print('strict loss with retained labels, dyadic cells:',run(0,1))
