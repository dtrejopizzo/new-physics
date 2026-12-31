from fractions import Fraction as F
for n in (2,10,100,1000):
    q=F(1,n)
    p=q/2  # t = pi/log(2)
    b=(1-p)/(1+p)
    d=(b-(1-q)/(1+q))/2
    assert d==(q-p)/((1+q)*(1+p)) and 0<d<q
    assert 6*d >= 1-b*b  # 2t > 6
    print(n,d,2*d/(1-b*b))
