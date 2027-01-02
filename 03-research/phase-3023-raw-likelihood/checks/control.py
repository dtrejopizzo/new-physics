from fractions import Fraction as F
pi=F(22,7)
nu=F('.005946')
theta=107700
# uniform lattice momentum shift
assert 400*nu/(2*theta) * 329 < F('.061')**2
assert 329**2>theta
h=F('3.144')
mu=(F('.736')+h*F('.061'))**2
assert F('.736')**2>F('.541') and mu<F('.87')
assert F('1.28')**2>mu*mu+mu
assert F('1.28')*(mu+2+3*F('.94'))<F('7.3') and F('.94')**2>mu
e=F(12,10**6)*(24+32*h*F('1.28')+8*pi*h*F('1.28')+16*h*h*F('7.3'))
assert F('.078')**2>nu
a=F('.078')*(F('.078')+e+F('.000144'))
print('transit error below millionths',e*10**6//1+1,'cross below millionths',a*10**6//1+1)
assert a<F('.008')
assert (F('.01')+F('.98')*F('.997')/2)**2*(1-2*F('.001')**2)>F('.248')
def ratio(i):
    l,x=F(i,10000),F(i+1,10000)
    s=(x+F('.008'))**2/F('.984')+(x/100+F('.008'))**2*100
    b=F('1.005')*s+F('.001')
    d=F('.707')*max(0,l*l-F('.000576'))
    return (24+82500*b*b)/(4*(1+25000*d*d))
assert F('1.005')**2*4*F('.248')>1
v=max(map(ratio,range(10000)))
print('risk ratio below thousandths',v*1000//1+1)
assert v<F("8.605")
