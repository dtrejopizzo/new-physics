from fractions import Fraction as F
pi=F(22,7)
h=F('3.144')
r=F(1,100000)
beta=F(6,10**10)
kb=F(1380649,10**29)
ev=F(1602176634,10**28)
assert kb*F('.03')/(4*beta*F('.1')*ev)>10000
assert F('.65')*F('.527')**2<F('.181')
assert 4*(24+32*F('3.14')*F('1.18')+8*F('3.14')**2*F('1.18')+16*F('3.14')**2*F('6.5'))>5000
assert F('.046')**2/(4*1260*5000)<F(84,10**12)
def check(root,nu,s,m,f,j,amp):
    assert root*root>4*pi*(1+F('.541')/nu)**2
    assert 200*nu/root<s*s
    assert (F('.736')+h*s)**2<m and m*m+m<f*f
    assert j*j>m
    e=2*r*(24+32*h*f+8*pi*h*f+16*h*h*f*(m+2+3*j))
    assert amp*amp>nu
    p=F('.01')+F('.98')*nu
    c=48*r
    assert (4*24*r+c)<F('.002')
    assert (F('.01')+F('.98')*F('.997')/2)**2*(1-2*F('.002')**2)>F('.248')
    assert c*(1+F('2.01'))<F('.0015') and F('2.01')**2*F('.248')>1
    def cell(i):
        l,x=F(i,10000),F(i+1,10000)
        S=x*x+F('.98')**2*(amp*(amp+e+24*r)+nu*x)**2/(p*(1-p))
        W=F('1.005')*S+F('.0015')
        d=F('.707')*max(0,l*l-2*c)
        return (24+82500*W*W)/(4*(1+25000*d*d))
    v=max(map(cell,range(10000)))
    print(root**2,'error ppm below',e*10**6//1+1,'risk ratio thousandths below',v*1000//1+1)
    return v
assert check(100,*map(F,['.020','.201','1.88','2.33','1.38','.142']))<F("32.240")
assert check(270,*map(F,['.0073','.074','.94','1.36','.97','.086']))<F("7.995")
assert kb*F('.03')/(4*F(84,10**12)*F('.1')*ev)>72900
