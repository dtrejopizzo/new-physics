from fractions import Fraction as F
count=0
for i in range(1,41):
    a=1+F(i,20)
    for j in range(1,40):
        t=F(j,40)
        c=t*a+(1-t)/a
        assert (a-c)*(c-1/a)==c*(a+1/a-c-1/c)
        x=F(j,7)
        assert (x+a)*(x+1/a)==x*(x+1/x+a+1/a)
        for sign in [-1,1]:
            vacancy=1/(1+a**sign)
            cold=int(sign<0)
            mix=t*cold+(1-t)*vacancy
            assert (1-t)*vacancy<=mix<=(1+t)*vacancy
            count+=1
print(count,'exact chart and thermal comparison checks')
