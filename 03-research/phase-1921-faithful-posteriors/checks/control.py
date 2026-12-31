from fractions import Fraction as Q
for N in (1,4,16,64):
    x=Q(1,2)**N
    terms=[Q(1,2)**i for i in range(1,N+1)]
    score=sum(t*(1-t) for t in terms)+x-x*x/3
    assert score==Q(2,3)
    error=sum(t*(1-score*(1-t)) for t in terms)+(1-score)*x+score*x*x/3
    assert error==Q(5,9) and 1-score==Q(1,3)
    print(N,'minimum prefix density',x,'Petz',error,'optimal',1-score)
