from fractions import Fraction as F
N=88000
q=F(9702,10000)
R=F(15,100)
a=F(1,5)
r=F(6,100)
def f(x):
    return 1+x/3+5*x*x/(33*(1-x))
def floor(h,c):
    x=(2*r/(1-h))**2
    assert x<1
    j=2*(f(x)+2*f(x/4))/(1-h)
    return 18/(q*q*c*c*j+42/(N*r*r))
def low(x):return int(x*10**6)
def high(x):return low(x)+1
blind=2*N*R**2*(a-a**3/6)**2
print("orbit scaled floor",low(blind))
full=F(3222339,10**6)
endpoint=F(3102495,10**6)
radius=F(12,1000)
assert radius/R<=F(1,10)
assert F(101,100)**2*(1-F(1,100))>=1
def gap(m):
    return 1-m/(2*N*radius**2)-2*F(101,100)*radius/(3*R*a)
print("simulation floors",low(gap(full)),low(gap(endpoint)))
for h in (F(686,1000),F(7,10)):
    print("collective floors",int(h*1000),*[low(floor(h,c)) for c in (F(53,100),F(4465,10000))])
assert floor(F(7,10),F(53,100))>full
# Independent calibrated bound on the main block
n=N-1800
w=F(90,100)
d=F(6,100)
h=F(686,1000)
V=1-h+F(14,15)*(d+F(64,10000))
m2=(1-d)**2*F(99,100)
u=1/(n*q*q*w)
known=2*N*V*(1+2/m2)*(u+3*u*u)+F(1,10**9)
print("calibrated ceiling",high(known))
print("scaled floor minus ceiling",low(floor(F(7,10),F(53,100))-known))
assert known<full
# Direct reflection reconstruction uses two cells
g=F(47,100)/(1-F(53,100)*F(95,100))*F(995,1000)
assert g>F(94,100)
p11=q*q*F(4465,10000)**2
p1=q*q*2*F(95,100)*F(47,100)*F(53,100)*F(83,100)
print("cell floors",low(p11),low(p1))
assert p11>F(18,100) and p1>F(36,100)
# Test the two nonzero upper entries of W in units of sqrt(2).
count=0
for h in (F(686,1000),F(695,1000),F(7,10)):
    d=(1-h)/4
    for i in range(15):
        u=F(i,100)
        p,m=d+u/2,d-u/2
        Fr=(1/p+1/m)/4
        Ft=(1/(p+d)+1/(m+d))/2
        assert Fr==2/(1-h)/(1-(2*u/(1-h))**2)
        assert Ft==2/(1-h)/(1-(u/(1-h))**2)
        X,Y=2*d/(p+d),2*p/(p+d)
        assert X+Y==2 and X*p==Y*d
        cost=1/Fr+2*(p*X*X+d*Y*Y)
        assert cost==1/Fr+8*p*d/(p+d)
        assert (cost==1/Fr+2/Ft)==(i==0)
        count+=1
print("triplet checks",count)
# Rational unit circle, nonzero transverse vectors and unequal vacancy weights.
count=0
for i in range(-10,11):
    t=F(i,100)
    C,S=(1-t*t)/(1+t*t),2*t/(1+t*t)
    for x,y in ((F(3,20),0),(0,F(1,10)),(F(-1,10),F(1,12))):
        a,b=C*x-S*y,S*x+C*y
        for G in (g,F(1),F(97,100)):
            j,k=G*(a+x)/2,G*(b+y)/2
            assert (j*j-k*k)*a+2*j*k*b==x*(j*j+k*k)
            assert 2*j*k*a-(j*j-k*k)*b==y*(j*j+k*k)
            count+=1
print("reflection checks",count)
