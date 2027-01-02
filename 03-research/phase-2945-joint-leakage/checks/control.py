from fractions import Fraction as F
from math import factorial
def el(x):
 return sum(F(x)**j/factorial(j) for j in range(110))
pi=F(22,7)
R,s,g,a=map(F,['.12','.225','.96','.8'])
N=72500
eps=8*N/el(25)+F(1,10**8)
def inv(n):
 x=(n+1)*s
 return 1/x+3/x**2
counts=2/el((5000*s-900)**2/(2*5000*s))
bad=counts+2/el(16000*s)+1/el(900*(g-a)**2/2)
hi=inv(16000)*2*(1/g**2+6*inv(5000)/a**4)+R**2*2*inv(5000)/a**2+4*R**2*(bad+eps)
I=F('.00032')
adv=F('.013')
assert I/2<adv**2
lo=4/(32000*s*(F('.5')/(1-R**2)+adv/(1-R))+24/R**2)-4*R**2*eps
print('risk lower floor and upper ceiling ppm',int(lo*10**6),int(hi*10**6)+1)
assert lo>hi
assert (2*F('.98')**2-1)**2<(1+F('.707'))/2 and F('1.414')**2<2
assert (F('.99')*F('.978'))**2-F('.135')**2>F('.954')**2
pilot=counts+16/el(900*(F('.98')*F('.135'))**2/2)
t,c,v=map(F,['.09','.8','.948'])
M,A=512,128
rounding=F(1,M*M)+F(1,2*M)+(pi/A)**2
beta=F('.13')
x=beta*(1-c)
up=sum(x**j/factorial(j) for j in range(12))+x**12/factorial(12)/(1-x/13)
neg=sum((-x)**j/factorial(j) for j in range(13))
sinh=(up-1/up)/2
Z=(up+c*neg+sinh/beta)/2
b=(I+Z-1)/beta+up*(rounding+F('.001'))
H=(1+v)/2/(1+t*(1-c))+(1-v)/2/(1-t*(1+c))
G=1-(1+t*b)*(1-s+s*H)
assert H<1 and G>0
size=F(1,100)+eps
for n in (12500,30500):
 miss=pilot+100/el(n*G)+eps
 print(n,'null mean upper ppm',int(b*10**6)+1,'size and miss upper ppm',int(size*10**6)+1,int(miss*10**6)+1)
assert size<F('.011') and miss<F('.05')
