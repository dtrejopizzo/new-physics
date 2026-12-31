from fractions import Fraction as F
for d in (4,16,64,256):
    for c in (F(1,10*d),F(1,d*d)):
        n=1+c
        g=1/(4-n)
        v=d*c+g*n*n
        w=d*c*c+2*g*c*n*n
        assert 3*c/2<=w/v<=2*c
        if w/v<7*c/4:
            print("below eventual margin",d,c,w/(v*c))
            assert d==4 and c==F(1,16)
        for x in (0,c,-c/3):
            for y in (0,c/2,-c):
                direct=d*(c+x)*(c+y)+g*((c+x)*(n*n+n*y)+(n*n+n*x)*(c+y))
                assert direct==w+(v+g*c*n)*(x+y)+(d+2*g*n)*x*y
    print(d,"18 averaged coefficients and two Schur margins passed")
