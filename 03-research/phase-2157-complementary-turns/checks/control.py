from fractions import Fraction as F
N,R,b,d,e=40000,F(3,20),F(3,100),F(1,5),F(98,100)
L=9/(1/(1-R**2)+2*(4*b*b+d*d/4)+42/(N*R**2))
q=e*F(99,100)
r=e/(2-e)
top=(1+2*r)/3
for h,z,w,g in [(20,5,10,10),(20,5,10,20),(20,5,10,30),(30,10,10,10)]:
    t=F(2*h,1000)
    low=((top-r*d*d/3)*(1-3*t*t)-4*r*F(w,1000)/9)*(1-F(z,1000))
    assert low>0 and 1-3*t*t>F(2,3)
    c=(low+top)/2
    tv=R*10*F(g,1000)**2
    U=2*(3+R**2*top**2+t*t+4*tv)/(c*c*q*q)
    B=200*(R*(top-c)+4*tv)/c
    gain=1-(U+B*B)/L
    print(h,z,w,g,'savings ppm floor',gain*10**6//1)
    if h==20 and g==10:assert gain>F(1,10)
