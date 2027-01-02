from fractions import Fraction as F
t,h,b,e,l=map(F,(".912",".012",".1",".0000605",".36832"))
assert 1+4*l<3 and 2*h*(t*t/2-4*e)<F(".010")
assert (8*h+2*h*h)*e<F(".00001") and b*F(22,7)*l/2<F(".058")
def B(s,a):
    return b*b*s*s/(2*a*(1-(b*s/a)**2))
L=2*h*B(t*t*l/2+e,t*t/2-e)+h*h*(B(e,e)+B(e,1-t*t-e))+B(2*h*e,F(".9"))
assert 50000*L<F(".33929")
R=F(".010")*B(F(".58"),1)+F(".00001")*B(2,F(1))
for n,f in [(103000,0),(99250,750),(0,100000)]:
    x=F(".33929")*n/100000+f*R
    risk=b*b*(1-(x/(2+7*x/32))**2)
    print(n,f,int(risk*10**9),"lower in billionths")
    assert (risk>F(".009716"))==(f<100000)
