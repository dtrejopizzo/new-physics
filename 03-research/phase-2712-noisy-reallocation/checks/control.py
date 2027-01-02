from fractions import Fraction as F
from math import comb
n=25000
t,h,M,p,P,a=map(F,(".912",".012",".00044",".0094",".0114",".05"))
q=t*t*h
assert q*F(".0432")<M and h*(t*t+F(".0811"))+F(".0002")<P
assert h*(F(".96")*t*t-F(".0011"))*F(".9998")>p
cost=(2*a*n*(P*M*M+M**4)+a*a*(P+M*M)**2)/((1-a*a)*q*q)
save=4*a*(p-M*M)/((1+a)*q)-a*(P+M*M)/((1-a)*q)
assert cost<F(".059") and save>F(".119")
assert 15**2<=n*q and 32**2>=4*n*q
assert n*p==235 and n*P==285 and F(285,55**2)<F(".1")
for j in range(180,341):
    for test,low in [(lambda x:x>=32,F(".017")),(lambda x:x<=15,F(".58"))]:
        assert sum(comb(j,i) for i in range(j+1) if test(abs(2*i-j)))>=low*2**j
assert 2*n*M*M/(p-M)<F("1.1") and F(".89")**10>F(".25")
assert (2*F(".9")**2*F(".017")*F(".58"))**2/4>F(".00006")
x=F(".33929")*F("1.025")
assert F(".01")*(1-(x/(2+7*x/32))**2)>F(".009716")
print("161 counts checked, trigger probability > .00006, scaled conditional gain > .060")
