from fractions import Fraction as F
count=0
for i in range(1,65):
    x=F(i,1024)
    d=x*x/16
    a=1-2*d
    eig=[(a+x)/2,(a-x)/2,d,d]
    assert sum(eig)==1 and min(eig)>0
    assert d-x/2<0
    t=1-4*d
    assert t*t+x*x==1+x*x/2+x**4/16>1
    assert (abs(eig[0]-a/2)+abs(eig[1]-a/2))/4==x/4
    for w2 in [F(1,3),F(1,5),F(2,7)]:
        s=x*w2/2
        eps=x*s/(16*(1+s))
        assert 4*eps+4*eps/s==x/4
        count+=1
print('64 spectral and CHSH identities,',count,'simulation thresholds passed')
