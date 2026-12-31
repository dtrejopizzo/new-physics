from fractions import Fraction as Q
area=weighted=0
for l,r,a,b in [(Q(1,3),Q(1,2),Q(3,2),Q(-1,2)),(Q(1,2),Q(1),Q(-1,2),Q(1,2))]:
    area+=a*(r*r-l*l)/2+b*(r-l)
    weighted+=2*a*(1/l-1/r)+b*(1/l**2-1/r**2)
assert area==Q(1,12) and weighted==1
print('area',area,'weighted bound',weighted)
p,t,b=Q(3,5),Q(1,2),Q(3,5)
x=p*t
d=2*p-1
assert 0<d<x and (x+Q(22,1000))**2<x*x+d*d*b*b<(x+Q(24,1000))**2
print('tilted gap in (11/1000,12/1000)')
