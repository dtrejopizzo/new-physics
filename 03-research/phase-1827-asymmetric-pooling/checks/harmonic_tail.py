from fractions import Fraction as F
def solve(y,real):
    def cost(t):
        c,d,e,v,w=t
        b=1-c
        return ((c+e)**2+(b+d)**2)/2+2*((c-w/2)**2+(b-v/2)**2)+real*((d+e)**2/2+2*((d-w/2)**2+(e-v/2)**2)+2*(v+w)**2)+(1-y)/y*(F(43,25)*b*b+X*y/(1-y)*(F(43,25)*c*c+F(68,25)*d*d+F(4,5)*d*v+F(113,75)*v*v)+F(68,25)*e*e+F(4,5)*e*w+F(113,75)*w*w)
    z=[F(0)]*5
    u=[[F(i==j) for j in range(5)] for i in range(5)]
    M=[[(cost([a+b for a,b in zip(x,y)])-cost(x)-cost(y)+cost(z))/2 for y in u]+[(cost([-a for a in x])-cost(x))/4] for x in u]
    for i in range(5):
        assert M[i][i]>0
        M[i]=[a/M[i][i] for a in M[i]]
        for j in range(5):
            if i!=j:M[j]=[a-M[j][i]*b for a,b in zip(M[j],M[i])]
    t=[r[-1] for r in M]
    c,d,e,v,w=t
    return t,cost(t)
def coeff(T,r):
    c,d,e,v,w=T
    b=1-c
    return (r*8*d*d-(1-r)*(2*d*d+2*v*v),
            r*8*e*e-(1-r)*(2*e*e+2*w*w),
            r*(4*d*e-8*(d*w+e*v)),
            r*(12*d*e+8*(d*w+e*v))-(1-r)*(4*d*e+4*v*w))
def price(y,X0,dc):
 global X
 X=X0
 Y=(1-y)/y
 P=Q=L=M=G=0
 for r in (0,1):
    T,C=solve(y,r)
    c,d,e,v,w=T;b=1-c;R=F(43,25)
    c+=dc*(1-r)
    b=1-c
    C+=(5+R*(X+Y))*dc**2*(1-r)
    gap=F(5,2)*(c*c+b*b)+R*b*b*Y+R*c*c*X-C
    assert gap>0
    A,B,H,J=coeff(T,r); den=(1+2*C)**2
    g=4*C-R*(X*c+Y*b)
    B0=2*R+limit*(8+R*(X+Y-2))
    h=limit*g/B0
    assert g>0 and c>0 and b>0
    G+=g*g/(B0*den)
    k=r*(4*C/b-4*R*Y-4*(2+R*Y)*h/b)/(1+2*R*Y)
    assert k>=0
    Q+=4*k*b*(2+R*Y)*h/den
    P+=(4*gap-10*c*c+max(0,A+abs(H)/2))/den
    Q+=(4*gap-10*b*b+max(0,B+abs(H)/2)+((F(k*k,2)+(4*k+k*k)*R*Y)*b*b-4*k*C*b))/den
    L+=(8*gap-20*c*b+max(0,J))/den
    M+=C/(1+2*C)
 return M,P,Q,L,G


slope=F(67,200)
limit=F(1,36)
for j in range(128):
    y=F(4,9)+F(j,1152)
    a,p,q,l,g=price(y,F(1,300),max(0,y-F(1,2))*F(9,10))
    assert a+slope*(y+F(1,1152)-F(1,2))<F(694,1000)
    assert max(p,q,l)<0 and g>F(3,4)
print('128 cells: intercept < .694, angular costs negative, harmonic credit > .75')
ratio=F(19,10)
assert 2*ratio/(1+ratio)**2>F(9,20)
assert F(9,20)*F(3,50)<limit
assert F(3,4)*F(9,20)>slope
assert F(4,5)*F(694,1000)<F(5,9)
for z,w in [(F(1,36),F(1,36)),(F(1,18),F(0))]:
    n=36
    vals=[F(1),F(4,9),z,w]
    ranks=[n*x for x in vals]
    assert all(x.denominator==1 for x in ranks)
    assert sum(ranks)+4*n//4==2*(n+n//4)
    bound=F(694,1000)+slope/18-F(3,4)*min(limit,2*z*w/(z+w))
    assert (bound<F(25,36))==(w>0)
    print('Fourier ranks',*[int(x) for x in ranks],'active bound',bound)
