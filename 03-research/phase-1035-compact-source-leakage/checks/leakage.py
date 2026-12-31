from fractions import Fraction as F
count=0
for i in range(1,31):
    r=F(i,13)
    for j in range(1,21):
        x=F(j,7)
        assert (x/4+F(1,2))**2 <= (1+r)*x*x/16+(1+1/r)/4
        for k in range(1,20):
            t=F(k,11)
            b=t/(t+x)
            assert (1-b)**2+b*b*x/t==x/(t+x)
            count+=1
print(count,'rational derivative and interpolation checks')
