from fractions import Fraction as F
t,h,e,a=map(F,(".912",".012",".000121",".0403"))
q=t*t*h
n=50000
for s in (0,t*t,1):
    assert s*h*h+(1-s*h)*(h*h*(1-s)/(1-s*h))==h*h
assert 2*(e/t**2)**2<(a-F(".04"))**2
assert (4*(q-h*e)/q**2-a*a)/n>F(".008")
v=F(".00802")
assert 4*(q+h*e)/q**2/n<v and 2/q+a<201
assert 3*v*v+201**2*v/n**2<F(".1187")**4
lower=F(".01")-F(".18")*a*a+F(".81")*F(".008")**2-100*F(".9")**4*F(".159")**8
upper=F(".01")/(1+100000*F(".01")*F(".95")**4*h*h/4)
assert lower>F(".009732")>F(".009716")>upper
print("fixed lower",lower,"tagged Q upper",upper)
