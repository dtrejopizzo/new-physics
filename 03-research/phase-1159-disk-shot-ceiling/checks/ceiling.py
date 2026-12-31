from fractions import Fraction as Q
p=Q(1,4)
for w,limits in [(p,(973,267)),(p*p+p*(1-p)/4,(988,452)),(p*p/2,(996,734))]:
    for delta,lo in zip((Q(1,10),Q(1)),limits):
        F=100000*Q(16,9)*(delta/128)**2*(w+Q(2,1000))
        risk=1/(1+F)
        assert Q(lo,1000)<risk<Q(lo+1,1000)
        print(w,delta,'risk at least',risk)
