from fractions import Fraction as F
N=120000
p=F(22,7)
eps=F(2*N-1,2**48)
tail=31*(p/(N+1))**2/F('.49')**2
a=F(1,2**24)
j=10*N
assert 30+F('.999')+eps+a<31
slew=3515*(1-F(1280,10**7))+2*p*(N-1)*eps/4+2*(tail+eps)+(2*p*j/4+2)*a
assert slew<3515
w=2*F('3.14')*j/4
delta=F('1.265')*F('1.000001')*a*(6*500/F('.9999')+2)/w
assert F('.000359039')+delta<F('.000365')
dist=12*100000*delta
assert dist<F('.00015')
print('highest extra index',j,'slew upper millionths',int(slew*10**6)+1,'HS upper trillionths',int(delta*10**12)+1,'transcript distance upper billionths',int(dist*10**9)+1)
