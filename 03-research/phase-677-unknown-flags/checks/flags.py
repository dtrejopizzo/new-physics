from fractions import Fraction as F
B=2304
N=42*B
r=F(3,20)
t=F(81,100)
L=F(43245,5969246)
assert 126*18+12<=B and 36*B<2**17
for a in [F(0),F(1,1000),F(1,500),F(1,100)]:
    v=18*(21+r*r+7*a)
    d=1-t+t*F(2,5)/30
    c=2*t*t/N
    b0=c*(v+(567-v)/B)+2*r*r*d*d+1/F(N)+r*r/F(N)+4*r*r*t/30/300
    b1=c*(567-v)*F(3,2)-4*r*r*d*d
    bound=b0+max(0,b1)/4
    root=F(0)
    hi=F(1)
    for _ in range(48):
        mid=(hi+root)/2
        if mid*mid>=bound:hi=mid
        else:root=mid
    upper=(hi+F(142,100)*r*t*a*F(49,20))**2
    print(a,'ratio ceiling /10000',-(-10000*upper/L//1))
assert 300**2<N
assert F(142,100)**2>2
assert 3*(F(7,9)+F(2,5)*(F(2,27)+F(1,90)))<F(49,20)
for p in (F(0),F(1,20),F(1,2),F(9,10),F(1)):
    A=C=total=F(0)
    for j in range(32):
        total+=A*(1-p)+C*p
        A,C=p*(1-A),(1-p)*(1-C)
        u=p*(1-p)
        assert total<=(j+1)*3*u/(2+u)
print('prefix mismatch checks OK')
