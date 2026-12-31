from fractions import Fraction as F
eta,g=F(9801,10000),F(98505,100000)
def budget(a,b,c,p,x,y):
    # B=[[a,sqrt3 b],[sqrt3 b,c]], vector=(x,sqrt3 y)
    assert a>0 and c>0 and p>0 and a*c>3*b*b
    def form(t):
        return ((c+t)*x*x-6*b*x*y+3*(a+t)*y*y)/((a+t)*(c+t)-3*b*b)
    assert form(0)<=p
    u=((c+p)*x-3*b*y)/((a+p)*(c+p)-3*b*b)
    v=((a+p)*y-b*x)/((a+p)*(c+p)-3*b*b)
    assert (u*x+3*v*y)**2==form(p)*((a+p)*u*u+6*b*u*v+3*(c+p)*v*v)
    return 4*form(p)
def tr(i,j):
    return F(1 if i==j else 19,20)
def branch(T,j):
    h=T*eta
    def word(b,c):
        return tr(0,b)*tr(b,c)*tr(c,j)/2
    P,B,C,W=word(0,0),word(1,0),word(0,1),word(1,1)/2
    L,D,R=(3*B+C)/8,(B-C)/8,(B+3*C)/8
    # two, order ac ab | bc
    two=budget(T*h*(R+W*(1-T)),T*T*g*D,T*T*(L+W*(1-h)),
               T*h*(R+W*(1-T)),T*h*R,T*T*g*D)
    # one, order b c | a
    a=T*(P/2+(1-T)*L+(1-h)*R+W*(1-T)*(1-h))
    one=budget(a,T*g*(1-T)*D,h*(1-T)*(2*R+W*(1-T)),a,
               T*(P/2+(1-h)*R),-T*g*(1-T)*D)
    return one+two
for i,U in enumerate([163884,169011,176107,183148,190877],1):
    T=1-F(i,100)
    J=branch(T,0)+branch(T,1)
    floor=4/(101000*J*F(397,396)+2400)-F(1,25*10**8)
    assert floor>F(U,10**9)
    print(T,-(-J*10**9//1),floor*10**9//1,U,10000*(1-F(U,10**9)/floor)//1)
