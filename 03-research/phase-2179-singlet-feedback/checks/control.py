from fractions import Fraction as F
q=F(9702,10000)
a=F(18,100)
b=F(90,100)
t=F(1019,1000)
l=F(724,1000)
def inv(p):
    z=1/(20000*q*q*p)
    return z+3*z*z
def box(p,P,e,E,h):
    x,X=p*e,P*E
    y,Y=p*(1-E),P*(1-e)
    v=min((1-e)**2,(E-F(95,100))**2)*P**2
    r=min(2*x*(1-x),2*X*(1-X))
    R=F(1,2)+2*v
    w,W=1-a*R,1-a*r
    d=max(0,(2*y*(1-a*X)-2*a*v)/W)
    D=2*Y*(1-a*x)/w
    B=Y*Y/w
    j=2*(1-P)*((1-a)*x-Y)/W
    J=2*(1-p)*((1-a)*X-y)/w
    u,U=min((2*x-1)/w,(2*x-1)/W),max((2*X-1)/w,(2*X-1)/W)
    k,K=(3*h-F(7,10))/2,F(7,10)
    V=1-h+F(4,3)*K*(D+J/100)
    c=t+b*k*(d-2*B+j/100)
    C=t+b*(K*(D+J/100)+F(3,4)*(F(7,10)-h))
    c0=t+b*(K*D+F(3,4)*(F(7,10)-h))
    low=c*(1-D)*F(99498,100000)
    high=c0*(1-d)
    g=1-(2*Y*X+2*v)/r
    G=1-2*y*x/R
    anglo=F(1,2)+min(u/(1-D)*F(503,1000),u*F(499,1000))
    anghi=F(1,2)+max(U/(1-D)*F(503,1000),U*F(499,1000))
    err=max(abs(anglo-l*K*G),abs(anghi-l*k*g*F(149,150)))/5
    L=l*l*F(85,100)*inv(a*r)
    extra=F(225,10000)*(-t*t+b*b/4+2*b*C*F(775,1000))
    var=(V*(2*C*C+1)+extra)*inv(w)
    bias=max((1-low)**2,(high-1)**2)
    return 40000*(var+F(1,10000*9999))+F(1,10**9)+900*(bias+high*(L+err**2))
def test(n,h):
    out=[]
    for i in range(n):
        p=F(47,100)+F(6*i,100*n)
        for j in range(n):
            e=F(95,100)+F(5*j,100*n)
            out.append((box(p,p+F(6,100*n),e,e+F(5,100*n),h),i,j))
    x,i,j=max(out)
    print(int(h*1000),int(x*10**6)+1,i,j)
    return x
def floor(r):
    x=(r/F(15,100))**2
    W=F(10,3)+F(300,179)+F(1200,969)+F(400,409)
    C=F(40,9)
    a=F(16,100)
    T=(W-C)/(F(5,3)+a)
    h=F(5,3)+a
    s=next(F(i,100) for i in range(100,0,-1) if h*x*F(i,100)**2<=a)
    def mom(k):
        return F(105,8)*sum(c*(1-s**(3+k+j))/(3+k+j) for j,c in ((0,1),(2,-2),(4,1)))
    # bound positive part by h*x*(t²-s²)
    extra=T*h*x*(mom(2)-s*s*mom(0)+x/(1-x)*(mom(4)-s*s*mom(2)))
    I=W+C*(x/3+5*x*x/(33*(1-x)))+extra
    return 18/(q*q*F(3,4)*I+42/(20000*r*r))
lower=floor(F(71,1000))
print("floor millionths",int(lower*10**6))
for h in (700,697,695,694,650):
    ceiling=test(48,F(h,1000))
    if h>=695:
        assert ceiling<lower
