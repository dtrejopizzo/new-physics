from fractions import Fraction as F
count=0
for j in range(1,100):
    s=F(j,100)
    for k in (0,1,5,10,15):
        delta=(1-s)/(2*10**k)
        e=s+delta
        det=(e-s*s)*e-s*s*(1-e)
        assert det==delta*(2*s+delta)>0
        assert (s-s*s)*s-s*s*(1-s)==0
        assert e-s*s>0 and e<1
        count+=1
print(count,'positive determinant fixtures at fixed transfer')
