from fractions import Fraction as F
d=256
pi=F(22,7)
v=F(1,250)
delta=F(1,4*d)
w=delta/2
L=128
D=100000
def sinc(k):
    x=(pi*k/d)**2
    return max(0,1-x/6+x*x/120-x**3/5040)
assert F(1,60)**2<4*F(1,6)*F(3,5040)
assert F(5,9)+F(1,100)<1
joint=1-(F(3,8)+pi/L)**2/2
tail=((pi/w+F(3,2))/D)**2
def full(x):
    return F(16,25)*x+F(9,25*d)
raw=F(1,d)+F(2,d*d)*sum((d-k)*sinc(k)**2 for k in range(1,d))*joint
timed=full(raw-tail)
port=full(F(1,d)+F(2,d*d)*sum((d-k)*min(1,2*v/(k*delta-w)) for k in range(1,d)))
for key,x in [('timed',timed),('port',port),('gap',timed-port),('seven',full(F(1,2)))]:
    print(key,int(x*10**6),'ppm floored')
assert full(F(1,2))<F(327108,10**6)<timed
assert timed>F(384951,10**6) and port<F(145176,10**6)
assert timed-port>F(239775,10**6)
