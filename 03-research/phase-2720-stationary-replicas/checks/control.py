from fractions import Fraction as F
c=F(21,20)
bound=c*c*F(5,4)/(2*F(19,20))
assert bound==F(441,608)
for i in range(1,100):
    b=F(i,100)
    for j in range(1,11):
        t2=F(j,200)/c
        h=(1-b)*t2
        def w(s): return 2*b*(1-b)+(1-2*b)*s
        ratio=c*c*(w(h)+w(0)/4)/(2*w(c*h))
        assert F(1,2)<ratio<=bound
        k=t2*(c-1)/(1-t2)
        lo,hi=k/2,F(1,2)
        q=(k-lo)/(hi-lo)
        assert 0<q<1 and t2+(1-t2)*(q*hi+(1-q)*lo)==c*t2
print('990 exact comparisons and scalar compression checks OK',bound)
