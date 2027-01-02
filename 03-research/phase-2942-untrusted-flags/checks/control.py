from fractions import Fraction as F
from math import factorial
def el(x):
 return sum(F(x)**i/factorial(i) for i in range(100))
R,s,g,a=map(F,['.12','.225','.96','.8'])
eps=800000/el(25)+F(1,10**8)
assert F('.99')*(1-F('.03'))>=g
def inv(n):
 x=(n+1)*s
 return 1/x+3/x**2
counts=2/el((5000*s-900)**2/(2*5000*s))
bad=counts+2/el(31250*s)+1/el(900*(g-a)**2/2)
hi=inv(31250)*2*(1/g**2+6*inv(5000)/a**4)+R**2*2*inv(5000)/a**2+4*R**2*(bad+eps)
lo=4/(72500*s/(2*(1-R**2))+24/R**2)-4*R**2*eps
assert lo>hi
print('risk lower floor and upper ceiling ppm',int(lo*10**6),int(hi*10**6)+1)
assert F('1.415')**2>2 and F('1.85')**2>2+F('1.415')
assert F('2.62')**2>4+2*F('1.415')
assert (2*F('.98')**2-1)**2<(1+F('.707'))/2 and F('1.414')**2<2
assert g*g-F('.135')**2>F('.95')**2
pilot=counts+16/el(900*(F('.98')*F('.135'))**2/2)
t,c,v=map(F,['.11','.85','.95'])
H=(1+v)/2/(1+t*(1-c))+(1-v)/2/(1-t*(1+c))
G=1-(1+t*F('.4096')*F('.0375'))*(1-s+s*H)
assert H<1 and G>0
size=F(1,100)+eps
miss=pilot+100/el(27500*G)+eps
print('size and miss upper ppm',int(size*10**6)+1,int(miss*10**6)+1)
assert size<F('.011') and miss<F('.01')
