from fractions import Fraction as Q
pi=Q(22,7)
l,h=Q('3.14'),Q('3.144')
assert Q('.65')*Q('.527')**2<Q('.181')
assert Q('3.4')*2*Q('.573')<4
assert 32*l*Q('1.18')>118
assert 8*l*l*Q('1.18')+16*l*l*Q('6.5')>1100
assert 4*201*2436>(1680-284)**2
beta=Q('.046')**2/(4*1260*1680)
assert Q(1380649,10**29)*Q('.03')/(4*beta*Q('.1')*Q(1602176634,10**28))>25000
nu=Q('.0125')
assert 25000>4*pi*(1+Q('.541')/nu)**2
s=Q('.126')
assert 200*nu<158*s*s and 158**2<25000
m=Q('1.29')
assert (Q('.736')+h*s)**2<m
f=Q('1.72')
assert m*m+m<f*f and Q('1.14')**2>m
j=f*(m+2+3*Q('1.14'))
assert 32*h*f<2*118 and 8*pi*h*f+16*h*h*j<2*1100
assert Q('.046')*24/201<Q('.0055')
assert 4*Q('.0055')+Q('.046')*24/284<Q('.026')
assert (Q('.01')+Q('.98')*Q('.997')/2)**2*(1-2*Q('.026')**2)>Q('.248')
assert Q('1.005')**2*4*Q('.248')>1
v=Q('.0026')
assert (1-1000*v*v)**100<59*(Q(2,27500)+Q(2,22500))/(3*Q('.181')/4)**2
assert (v-Q('.032')**2)/2<Q('.0008')
b=Q('.112')
assert b*b>nu
P=Q('.01')+Q('.98')*nu
def cell(i,p):
    l,x=Q(i,10000),Q(i+1,10000)
    S=x*x+Q('.98')**2*(b*(b+Q('.046'))+nu*x)**2/(P*(1-P))
    W=Q('1.005')*S+2*p
    d=Q('.707')*max(0,l*l-2*p)
    return (24+82500*W*W)/(4*(1+25000*d*d))
for p in map(Q,['.0055','.0008']):
    top=max(cell(i,p) for i in range(10000))
    print('p cap',p,'ratio below thousandths',top*1000//1+1)
    assert top<(Q('37.637') if p==Q('.0055') else Q('13.961'))
