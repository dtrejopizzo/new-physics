from fractions import Fraction as Q
p,c=Q(7,10),Q(1,2)
for costs in [(3,4,1,2),(1,2,3,4)]:
    a,b,h,k=[Q(i,40) for i in costs]
    assert p+a+b+h+k+Q(4,80)==1
    words={'24':a,'13':b,'14':(h+k)/2,'23':(h+k)/2}
    for i in '1234':
        cross=sum(v for w,v in words.items() if i in w)
        aux=sum(Q(1,80) for w in ('2','4','234','124') if i in w)
        assert cross==Q(11 if i in '13' else 9,80)
        assert cross+aux+p/2==Q(1,2)
    print(costs,'Fisher bound',sum(c*c/(p+Q(i,20)) for i in sorted(costs)[:2])/2)
