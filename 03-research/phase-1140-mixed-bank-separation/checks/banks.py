from fractions import Fraction as Q
for d in (8,16,32,64):
    m=d*d
    n=m+3-d
    assert d*(Q(1,d)+Q(3,d))==4
    assert Q(3,d)<Q(3,4)
    assert d+n==m+3
    assert Q(1,2**(d+n))>Q(1,4**(8*(m+d+3)))
    print(d,n,'rank',d,'B trace',4)
