from fractions import Fraction as F
for i in range(1,100):
    s=F(i,200)
    p=max(4*s+F(3,2),2*s+2)
    assert max(min(p/2-1,F(1,2)),3*s/2)<2*s
for i in range(1,33):
    t=F(i,64)
    for j in range(1,i+1):
        a=F(j,64)
        y=a/(a*a+t*t)
        z=(1-a*y)**2+t*t*y*y
        assert z==t*t/(a*a+t*t) and z>=F(1,2)
        assert a*z<=t/2 and 1-a>=F(1,4)
        for d in (-1,1):
            assert (1-a*(y+d))**2+t*t*(y+d)**2==z+a*a+t*t
print('99 smoothness and 528 scalar cases passed')
