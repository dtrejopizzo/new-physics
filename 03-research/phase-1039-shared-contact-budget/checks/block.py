from fractions import Fraction as F
n=0
for i in range(1,101):
    # units gamma/pi and 2beta/pi respectively
    g=F(i,50)
    for j in range(1,40):
        b=F(j,40)
        threshold=4*g/(1-b)
        for scale in [F(1,2),F(1),F(5,4),F(2)]:
            C=threshold*scale
            residual=1-b-4*g/C
            assert (residual>0)==(scale>1)
            if residual>0:
                r=residual/3
                core=b+residual/3
                assert C*(1-core-r)>4*g and core>b
            n+=1
# at most two disjoint supports enter a translated difference
for i in range(-8,9):
    for j in range(-8,9):
        assert (i-j)**2<=2*(i*i+j*j)
print(n,'exact block slack checks and 289 overlap bounds')
