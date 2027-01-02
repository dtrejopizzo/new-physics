from fractions import Fraction as F
def reciprocal_exp(x):
    assert x>0
    term=total=F(1)
    for k in range(1,41):
        term*=x/k
        total+=term
    return 1/total
def shortage(mu,m):
    assert mu>m
    return reciprocal_exp((mu-m)**2/(2*mu))
assert (2-4*F(66,1000))**2>3
assert 2*F(23,100)**2 < (1-F(94,100)**2)*F(39,40)**2
assert F(1,80)+F(6,400)+F(1,5000)==F(277,10000)
t=F(2,5)
# positive Taylor series with tail ratio at most t/4 after degree three
assert 1+t+t*t/2+t**3/6/(1-t/4)<F(3,2)
a=reciprocal_exp(1200*F(66,1000)*(1-reciprocal_exp(t))-52*t)
b=reciprocal_exp(52*t-1200*F(277,10000)/2)
b+=4*reciprocal_exp(110*F(23,100)**2)
b+=2*shortage(10000*F(9,10)**6/18,220)
b+=shortage(80000*4*F(9,10)**10/81,1200)
assert a<F(1,100) and b<F(4,100)
print('Upper bounds per million, false rejection and miss:',a*10**6//1+1,b*10**6//1+1)
