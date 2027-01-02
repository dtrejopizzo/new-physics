from fractions import Fraction as F
from math import factorial
def el(x):
 return sum(F(x)**i/factorial(i) for i in range(100))
h,b,t,a,z=map(F,['.0002','.000002','.015','.9','.08'])
q=1-z
w=2*t/q
s0=F('.225')*(1-h-F('.001'))**2
V=F('.328')
assert F('.1')+F('.9')*(1-F('.4994'))**2<V
assert (1+2*h/F('.4994'))**2< F('1.01')
assert (F(3,8)/F('.41'))**2 < (1-w)**5
j=t/z
assert (1+j/2+j*j/2)**2*(1-j)>1
assert F('3.163')**2*(1-a)>1 and (1+w)*F('.98')**2<1
assert w+a<1 and t*t/a<w
def g(s):
 L=4*h+s*F('.15')**2/8
 return (t*(F('.12')*F('.923')*s*(1-F('.15')**2/8)-L)-t*t/a*V)/2-F('.41')*(t*t*2/q*F('1.01')*s+(t*t/a)**2*V)-t*t/2/z*L-F('2.163')*(F('.642')*h)**2
alpha=F(15,2**24-1)
G=g(s0)
assert g(1)>G>0
r=1-alpha/(1-alpha)
assert r*(1+alpha)**2>=1
assert alpha*F('3.163')/(1-g(s0))+(1-alpha)*(1+alpha)/(1+5*alpha)<1
for N,n in [(72500,66000),(100000,70000)]:
 eps=8*N/el(20)+F(1,10**8)
 x=n*G-5*alpha*(N-n-2500)
 fail=13/el(x)+eps
 print(N,n,'gain ppb floor',int(G*10**9),'joint miss ppm ceiling',int(fail*10**6)+1)
 assert fail<F('.05')
 p=F('.04') if N==72500 else F('.20')
 assert F('.095')*(N-n-2500)-N*p/10>20
 assert 1/el(20)<F(1,10**8)
 assert fail+F(1,10**8)<F('.05')
