from fractions import Fraction as Q
c=Q(2,3)
k=Q(3,4)
h=Q(9,10)
R=Q(31,2)
J=Q(1,2)+Q(15,16)*(c-2*c**3/3+c**5/5)
M=-Q(5,32)*(1-c*c)**3
assert J==Q(625,648)
assert 36*h*(1+c)+Q(2*36**2,9)==342
assert Q(282,100)**2<8
bound=Q(282,100)-10/(k*h*h)-48*h*(c*J-M)+12*(R*J+h*M)-k*(R*R+h*h/7)/2-48*J
assert bound>Q(9,100)
print('rational lower certificate',bound)
for g in range(37):
    for i in range(101):
        w=Q(i,100)
        r=R-h
        a=g*r-k*r*r/2-Q(2*g*g,27)
        assert 2*a+k*r*r-2*g*r*(1-w)+g*g*w*(1-w)/3==(2*g*r-Q(g*g,9))*w-g*g*(w-c)**2/3
print('3737 tangent identities OK')
