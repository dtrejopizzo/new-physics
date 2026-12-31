from fractions import Fraction as Q
p,c,M=Q(7,10),Q(1,2),Q(1,5)
m=c*c/(p+2*M)**2
L=c*c/p**2
h=2*c*c/(p+2*M)**3
H2=2*c*c/p**3
def S(xs,f):
    return sum(map(f,sorted(xs)[:2]))/2
for costs in [(3,4,1,2),(1,2,3,4)]:
    a,b,d,e=xs=[Q(i,20) for i in costs]
    ys=[(a+b)/2]*2+[d,e]
    third=sorted(xs)[2]
    n=1
    while n*n*h*m*third<1:
        n+=1
    C=L*(n+M/(m*third))
    def drop(f):
        return S(xs,f)-S(ys,f)
    D=drop(lambda t:(2*M-t)**2)
    F=drop(lambda t:c*c/(p+t))
    assert b-a==Q(1,20) and D==(Q(1,1600) if a<b<d else 0)
    assert min(m/(4*M),h/2)*D<=F<=max(L/(2*M),H2/2)*D
    print(costs,'geometry',D,'Fisher enclosure',F/(1+C),F)
