from fractions import Fraction as F
N=100000
p=F(99,100)
u=F(2467214,10**6)
for k in range(5):
    hit=(2*p)**k/17
    cap=16*hit/15
    print('bits',k,'local trace',hit,'global cap',cap)
    if k<=2:
        for j in range(1,100):
            q=F(j,100)
            if q>cap and (q/cap)**j*((1-q)/(1-cap))**(100-j)>2:
                break
        low=N/(N*q*F(8,7)+1536)
        assert low>u
        print('with hint trace cap',q,'risk lower floor ppm',int(low*10**6))
    if k==4:
        high=1/hit
        lower=N/(N//2*F(8,7)+1536)
        assert high<lower
        print('oracle upper ceil ppm',int(high*10**6)+1,'pilot lower floor ppm',int(lower*10**6))
# Up to two perfect early bits or an occasional complete leak.
a=F(97,100)*F(64,255)+F(3,100)
q=F(33,100)
assert q>a and (q/a)**33*((1-q)/(1-a))**67>2
low=N/(N*q*F(8,7)+1536)
print('burst lower',int(low*10**6))
assert low>u
