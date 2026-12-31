from fractions import Fraction as F
def exp(x):
    a=s=F(1)
    for k in range(1,41):
        a*=x/k
        s+=a
    return s,s+a*x/41/(1-x/42)
b=F(19,100)
h=F(1,100)
assert exp(F(165,100))[1]*b<1
assert F(18,1000)+2*(exp(h)[1]-1)+h*h/b<F(4,100)
S=(1+exp(F(2,5))[1])/exp(F(32,5))[0]
lo=4/(24+400000*S/31)
hi=(F(117,100000)+(b/25)**2)/(b-F(15,1000))**2+4/exp(F(45,4))[0]
assert lo>F(51664,10**6)
assert hi<F(4015,100000)
assert lo-hi>F(115,10000)
print('Millionths: static lower',int(lo*10**6),'calibrated upper',1+int(hi*10**6),'gap lower',int((lo-hi)*10**6))
