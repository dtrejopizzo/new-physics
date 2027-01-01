from fractions import Fraction as F
count=0
for a in [1,2,4,8,16,32]:
    for m in range(a,2*a):
        for z in [0,F(1,7),1,17,1024]:
            center=z+F(3*a,2)
            t=1-(z+m)/center
            assert abs(t)<=F(1,3)
            for r in (1,3,10):
                val=sum(t**k for k in range(r))/center
                assert 1-(z+m)*val==t**r
                count+=1
assert 1+2*F(22,7)<20
assert F(85,105)**2>F(1,2)
print(count,'exact remainders and two scale inequalities')
