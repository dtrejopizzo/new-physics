from fractions import Fraction as F
from math import isqrt
def f(n):return F(n,10**6)
b=f(54000);j=1-b
V=f(193435)
Clo=f(188000)
assert f(214922)*F(9,10)>f(193429) and f(214927)*F(9,10)<V
assert f(193429)**2-f(41000)**2-f(14000)**2>Clo**2
# u=1-cos(theta), l=1-ku
for i in range(304):
    a,c=F(i,1000),F(i+1,1000)
    k,K=F(324,1000),F(325,1000)
    l,L=1-K*c,1-k*a
    sl=F(isqrt(int(a*(2-a)*10**16)),10**8)
    su=F(isqrt(int(c*(2-c)*10**16))+1,10**8)
    Bl=f(17143)*sl/L
    Bu=f(17145)*su/l
    El=f(17143)*(1-(1-k)*c)/L**2
    Eu=f(17145)*(1-(1-K)*a)/l**2
    Zl=F(9,10)*(f(19100)+f(25842)*(1-c))/L
    Zu=F(9,10)*(f(19101)+f(25846)*(1-a))/l
    Hl=F(9,10)*((1-K)*f(25842)-K*f(19101))*sl/L**2
    Hu=F(9,10)*((1-k)*f(25846)-k*f(19100))*su/l**2
    assert Bu<f(14000) and Zu<f(41000) and Eu<f(17165)
    assert max(Bu*Eu-Zl*Hl,Zu*Hu-Bl*El)<Clo*f(800)
    assert Hu<(f(6800) if i<175 else f(9200))
    assert El**2+Hl**2>(f(17100) if i<175 else f(17950))**2
def pair(t):
    return j/(j-t)+b/(b+t)+(1-2*b)**2/(2*b*j+(1-2*b)*t)
assert pair(V)>F(435,100)
print('pair millionths',*[int(10**6*pair(V)*f(d)**2) for d in (17100,17950)])
# orientations: largest cosine x in [1/2,1], parameter r=tan(angle/2)
M=10**6
def up(x,y):return (x+y-1)//y
def tri(H):
    best=0
    for n in range(579):
        # r=n/1000, each cosine changes by <=.002
        den=10**6+n*n
        A=M*(10**6-n*n)//den
        B=1732051*n*1000//den
        axes=[A,-A//2+B,-A//2-B]
        choices=[]
        for X in axes:
            x=max(-M,X-2005)
            z=min(M,X+2005)
            y=isqrt(M*M-max(0,x,-z)**2)+1
            va=up(1035*H*(M+400+z),3000*M)
            vb=up(1035*(17165*y+28*H*1000+800*max(-x,1029000+z)),3000*M)
            ta=149000*(M+x)//(3*M)
            tb=max(0,978*(186000*M+min(193435*x,188000*x)-14000*y)//(3000*M))
            if tb==0:ta=0
            choices.append([(ta,va),(tb,vb)])
        for a in range(8):
            rows=[choices[i][a>>i&1] for i in range(3)]
            e=sum(v for t,v in rows)
            total=0
            for m in range(8):
                n1=bin(m).count('1')
                T=sum(t for i,(t,v) in enumerate(rows) if m>>i&1)
                U=sum(v for i,(t,v) in enumerate(rows) if m>>i&1)
                # B/(bj) * (U-b e)^2 / (h+T), in billionths
                total+=up(54**n1*946**(3-n1)*(1000*U-54*e)**2,54*946*10**6*(36720+T))
            best=max(best,total)
    return best
for H,cap in ((6800,1162000),(9200,1339000)):
    bound=tri(H)
    assert bound<cap
    print("trine upper billionths",H,bound)
