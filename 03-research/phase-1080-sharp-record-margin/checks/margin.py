from fractions import Fraction as Q
b=Q(1,16)
for n in (10,20,100,1000):
    d=Q(1,n)
    for m,a in [(0,2*b),(Q(3,5),b*(Q(4,5)+d/4))]:
        g=a*a-b*b*(1-m*m)
        assert g>0 and a<=Q(1,8)
        gap=b*b*d*d+sum(max(Q(0),b*b*(1-(m+h*d)**2)-a*a) for h in (-1,1))/2
        assert gap==(b*b*(Q(2,5)*d+Q(15,32)*d*d) if m else b*b*d*d)
        print(n,m,g/(3*a*a),gap)
