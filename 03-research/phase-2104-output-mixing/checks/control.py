from fractions import Fraction as F
from itertools import product
from math import prod,isqrt
def experiment(e,alt,d):
    tab={}
    for j in (1,2):
        for s,L in ((0,F(1,100)),(j,F(99,100))):
            for a,b in product(range(2),repeat=2):
                W=L*F(1 if a==b else 19,40)
                p=[e*(s==1)/2,e*(a+(s==2 and alt==b))/2,e*b/2]
                for bits in product(range(2),repeat=3):
                    row=tab.setdefault(bits[:d],[0,0])
                    row[j-1]+=W*prod(t if bit else 1-t for t,bit in zip(p,bits))
    assert all(sum(v[i] for v in tab.values())==1 for i in (0,1))
    return {k:((a+b)/2,(a-b)/2) for k,(a,b) in tab.items()}
L=F(99,100);g=F(1,2);b=F(9,80);v=g*b
def psd(x,y,z):
    return x>=0 and z>=0 and x*z>=y*y
def solve(e,alt):
    t=experiment(e,alt,3)
    if alt==2: alt=0
    a,u=t[0,1,0];c,w=t[0,0,1]
    f=e*v*(1-L/2-e*L/4);h=e*v*(L/2-e*L/4)
    assert a*c>f*f
    off=(2*h-f*(u/a+w/c))/(a+c-f*f*(1/a+1/c))
    i=(u-f*off)/a;j=(w-f*off)/c
    direct=sum(y*y/x for x,y in t.values())
    J=direct+u*i+2*h*off+w*j-u*u/a-w*w/c
    r=t[1,0,0][0]
    k=e*g*L/8*(1-alt*e/2);m=alt*e*e*L*b/4
    P=t[1,1,0][0];Q=t[1,0,1][0];R=e*e*L*v/4
    assert P*Q>R*R
    z=alt*e*e*L*b/4;d=alt*e*e*L*g/16
    X=(Q*z*z+P*d*d-2*R*z*d)/(P*Q-R*R)
    B,D=t[0,1,1]
    k=e*g*L/8;m=e*e*L*b/4
    assert psd(a-2*u-4*k*k*(1+(1-e/2)**2)/r,f-2*h-4*k*m*(1-e/2)/r,c-2*w-4*m*m/r)
    assert B-2*D>=4*X
    # Q=T^2+alpha*(Tblock-mu)
    mu=a*i+2*f*off+c*j
    alpha=h/f-i-j
    def avg(p,vv,der=False):
        # polynomial in score and indicator
        total=0
        for key,(base,delta) in t.items():
            if key not in [(0,1,0),(0,0,1)]:
                total+=(delta if der else base)*p(delta/base,0)
        # reduce via quadratic modulo characteristic polynomial
        P=[p(F(z),1) for z in range(5)]
        x0,x1=1,0
        for idx in range(5):
            total+=P[0]*(((u+w) if der else (a+c))*x0+((u*i+2*h*vv*off+w*j) if der else (a*i+2*f*vv*off+c*j))*x1)
            P=[(y-x)/(idx+1) for x,y in zip(P,P[1:])]
            x0,x1=-idx*x0+(off*off-i*j)*x1,x0+(i+j-idx)*x1
        return total
    def W(t,d):return t*t+alpha*(d*t-mu)
    def T(t,d):return t
    for vv in (1,4):
        A=avg(T,vv);G=avg(W,vv,True)
        assert avg(W,vv)==avg(T,vv,True)>=J
        assert avg(lambda t,d:t*t,vv)<=J
        base=avg(lambda t,d:W(t,d)**2,vv)-2*avg(lambda t,d:t*W(t,d),vv,True)
        assert abs(A)<F(1,100) and abs(G)<F(1,2) and base<-F(2,100)
    print(e,int(direct*10**9),int(J*10**9),int(J/direct*10**6))
    return J,direct
for e in (F(2,5),F(9,10),F(1)):
    values=[solve(e,a) for a in range(3)]
    assert values[1][0]>values[0][0]>values[2][0]
    assert values[1][1]<values[1][0]<F(1017,1000)*values[1][1]
