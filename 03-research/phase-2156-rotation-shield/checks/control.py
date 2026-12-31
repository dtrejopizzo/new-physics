from fractions import Fraction as F
N,R,b,d,e=40000,F(3,20),F(3,100),F(1,5),F(98,100)
L=9/(1/(1-R**2)+2*(4*b*b+d*d/4)+42/(N*R**2))
q=e*F(99,100)
r=e/(2-e)
top=(1+2*r)/3
for h,z in [(0,0),(20,5),(30,10),(40,10),(50,20)]:
    t=F(2*h,1000)
    low=(top-r*d*d/3)*(1-F(z,1000))*(1-3*t*t)
    c=(low+top)/2
    U=2*(3+R**2*top**2+t*t)/(c*c*q*q)
    B=200*R*(top-c)/c
    gain=1-(U+B*B)/L
    print(h,z,'savings ppm floor',gain*10**6//1)
    if h==20:assert gain>F(1,10)
