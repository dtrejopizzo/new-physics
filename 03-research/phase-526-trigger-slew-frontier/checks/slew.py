from fractions import Fraction as F
d=255
pi=F(22,7)
n=[j*j%509 for j in range(d)]
v=F(2,100)
weights=[0]*509
for i,a0 in enumerate(n):
    for j,b in enumerate(n):
        x=F(3*abs(i-j),d)**2
        weights[abs(a0-b)]+=min(1-x/6+x*x/120,F(d,3*max(1,abs(i-j))))
assert weights[0]==d
def ceiling(speed):
    mean=sum(c*min(1,(2*speed*2036+F(1,32))/max(1,k)) for k,c in enumerate(weights))/(d*d)
    return F(16,25)*mean+F(9,25*d)
upper=ceiling(v)
tail=((65152*pi+40)/1499900)**2
routing=pi*pi/(3*32**2*30)
grid=pi/4096
phase=F(1,8)*F(1,8)
a=F(19,20)
err=F(1,50)
base=F(694678,10**6)-routing-tail-grid-phase
assert base>F(4,9)
lower=F(16,25)*(a*a*base-2*a*err)+F(9,25*d)
for title,x in [('upper',upper),('lower',lower),('gap',lower-F(227108,10**6))]:
    print(title,int(x*10**6),'ppm floored')
assert upper<F(327108,10**6)<lower
