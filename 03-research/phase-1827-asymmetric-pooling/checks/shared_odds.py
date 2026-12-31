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
def price(y,X0,k0,dc):
 global X
 X=X0
 Y=(1-y)/y
 P=Q=L=M=0
 for r in (0,1):
    T,C=solve(y,r)
    c,d,e,v,w=T;b=1-c;R=F(43,25)
    c+=dc*(1-r)
    b=1-c
    C+=(5+R*(X+Y))*dc**2*(1-r)
    gap=F(5,2)*(c*c+b*b)+R*b*b*Y+R*c*c*X-C
    assert gap>0
    A,B,H,J=coeff(T,r); den=(1+2*C)**2
    k=k0*r
    P+=(4*gap-10*c*c+max(0,A+abs(H)/2))/den
    Q+=(4*gap-10*b*b+max(0,B+abs(H)/2)+((F(k*k,2)+(4*k+k*k)*R*Y)*b*b-4*k*C*b))/den
    L+=(8*gap-20*c*b+max(0,J))/den
    M+=C/(1+2*C)
 return M,P,Q,L

X=F(1,62);lam=F(16,100);a0=F(41,20)
U0=V0=P=E=Q=L=M=S=0
for r in (0,1):
 T,C=solve(F(1,2),r)
 c,d,e,v,w=T;b=1-c;k=2*r;R=F(43,25)
 gap=F(5,2)*(c*c+b*b)+R*b*b+R*c*c/62-C
 A,B,H,J=coeff(T,r); den=(1+2*C)**2
 P+=(4*gap-10*c*c+max(0,A+abs(H)/2))/den
 Q+=(4*gap-10*b*b+max(0,B+abs(H)/2)+r*((2+12*R)*b*b-8*C*b))/den
 L+=(8*gap-20*c*b+max(0,J))/den
 M+=C/(1+2*C)
 U0+=(c*c+d*d+v*v)/den
 V0+=((1+3*r)*b*b+e*e+w*w)/den
 E+=(R*b*b*(1+2*r)+F(68,25)*e*e+F(4,5)*e*w+F(113,75)*w*w)/den
 S+=b*b/den
 assert gap>0
 if r:R2=b*b/den
# Last axis is real. Bound the tilted cross term by Young's inequality.
D=4*R*abs(c*b)/den
extra=D**2/(4*62*F(3,50))
assert P+2*a0*S<0 and Q+F(3,50)<0 and L+4*lam*(2*S+3*R2)<0
assert E+extra<F(3,25)
assert M-lam*S<F(6912,10000)
assert F(6912,10000)+F(3,25)/40<F(25,36)
# Squared prices in the two-axis direct sum, normalized by 2h per axis
assert 10*(U0+V0)<4
O=E-2*R*R2-R*S
assert O>=R*R2
assert Q+3*R*R2+4*O/5<0
print('DJ DK FK tilt audit OK')
slope=F(67,200)
for j in range(128):
 y=F(4,9)+F(j,1152)
 a,b,c,d=price(y,F(1,300),2,max(0,y-F(1,2))*F(9,10))
 assert max(b,c,d)<0,j
 assert a+slope*(y+F(1,1152)-F(1,2))<F(6943,10000),j
print('128 cells, angular coefficients negative, affine intercept < 6943/10000')
