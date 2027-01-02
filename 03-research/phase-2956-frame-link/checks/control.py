from fractions import Fraction as F
from math import factorial
def el(x):
 return sum(F(x)**j/factorial(j) for j in range(110))
pi=F(22,7)
R,s,g,a=map(F,['.12','.225','.96','.8'])
N=72500+3*7000+6000+498
eps=8*N/el(25)+F(1,10**8)
thermal=N*(1+1/(1-1/el(1)))/el(28)
assert thermal<F(20,10**8)
eps+=thermal+N/el(28)/(1-1/el(1))
eps+=N*256/el(35)
print("total TV upper ppb",int(eps*10**9)+1)
def inv(n):
 x=(n+1)*s
 return 1/x+3/x**2
counts=2/el((5000*s-900)**2/(2*5000*s))
bad=counts+2/el(16000*s)+1/el(900*(g-a)**2/2)
hi=inv(16000)*2*(1/g**2+6*inv(5000)/a**4)+R**2*2*inv(5000)/a**2+4*R**2*(bad+eps)
assert (2*F('.98')**2-1)**2<(1+F('.707'))/2 and F('1.414')**2<2
assert (F('.99')*F('.978'))**2-F('.135')**2>F('.954')**2
pilot=counts+16/el(900*(F('.98')*F('.135'))**2/2)
t,c,v=map(F,['.09','.8','.948'])
M,A=512,128
rounding=F(1,M*M)+F(1,2*M)+(pi/A)**2+F('.001')
theta=F('.04')
pos=1-c+theta*(1-c)**2
neg=1+c-theta*(1+c)**2
scale=(pos+neg)/2
assert 0<pos<neg
r,eta,h,palarm=map(F,['.96','.665','.65','.00001'])
assert h*r*eta>=4*(1-r)*t*(1/theta+1-c+neg)
base=(1-c)**2/2+rounding
b=(pos**2/(2*scale)+scale*rounding)
cells=256
delta=F(1,1000)
norm=1-4*delta/3
cap=F(7,10)
assert cap*F(95,100)==eta
assert (F(7,10**6)+256*F(1,10**8))<=palarm
peak=cap/(norm*(1-cap))
assert cells*cap/(norm*(1-cap)+cap*delta/3)>596
assert peak*cells<600 and peak<4 and 2/delta+4<2010
tail=F(1,6*cells)+delta/3+delta/cells
tail=(1-r)*(tail+F(1,factorial(10)))
root=F(63,10000)
print("reader residual upper ppb",int(tail*10**9)+1,"peak rate times T upper",int(peak*cells)+1)
assert root**2>=tail
b+=(1/theta+1-c+neg)*tail
H=(1+v)/2/(1+t*(1-c))+(1-v)/2/(1-t*(1+c))
m=1-t*(1+c)
assert m>h
G=1-(1+t*b)*(1-s+s*H+palarm*h/(m*(m-h)))
size=F(1,100)+eps
delta=F(".06")
fail=6/el(7000*delta**2/2)
w=F(".993")
assert F(".999")**2-3*delta**2>=w**2 and w*F(".998")>=F(".99")
miss=fail+pilot+100/el(30500*G)+eps
print('gain ppb',int(G*10**9),'size and miss upper ppm',int(size*10**6)+1,int(miss*10**6)+1)
assert G>0 and miss<F('.05')
B=1/(1-R)
cost=F('.00001')
D=32000*s/(2*(1-R**2))+24/R**2
penalty=(4*R**2+cost*N)*eps
high=hi+4*R**2*fail+cost*N*(palarm+eps)
C=8*B**2
q=1-r
beta=q*tail/(1-r)
alpha=4*q/((1-q)*eta)
baseD=D+32000*C*beta
assert cost>4*C*(1+alpha)/baseD**2
low=4/baseD-penalty
assert low>high
print('locally gauge invariant reader permille 40 priced floor ppm',int(low*10**6))
assert N==99998
rho=F('.98')
assert w*F('.99')>=rho
m=166
badlink=6/el(m*rho**2*F(".7")**2/6)
angleOffset=F('.05')
rms=F('.025')
assert rms**2>=(F(15,m*m)+F(12,m**3))/rho**4
assert F('.59')*(1+F('.71'))>=1 and F('.71')**2<F(".51")
cross=F('.138')
assert cross**2>=F(3,m)/rho**2
bias=F('.004')+F('.59')*rms+angleOffset*cross+angleOffset**2/2
assert F('.996')*(F('.71')*(1-angleOffset**2/2)-angleOffset*F(".7"))>F(".66")
rare=1/el(32000*s/8)+4/el(3600*F('.35')**2/2)
angle=pi**2*((inv(32000)+F(1,6000))/w**2/4+bias**2/4+rare+badlink+fail+eps)
print('trials',N,'stored upper ppm',int(high*10**6)+1,'link failure ppm',int(badlink*10**6)+1)
print('circular MSE ppb',int(angle*10**9)+1,'combined upper ppm',int((high+angle/100)*10**6)+1)
assert high+angle/100<low
assert F('.998')*w>=F('.99')
assert angle<F('.002997') and high+angle/100<F('.000705')<F('.000738')<low
