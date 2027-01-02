from fractions import Fraction as F
from math import factorial
from itertools import combinations
def el(x):
 return sum(F(x)**i/factorial(i) for i in range(100))
pairs=list(map(set,combinations(range(4),2)))
def D(x):
 return ((0 in x)-(1 in x))*((2 in x)-(3 in x))
def L(x):
 return int(x not in [{0,2},{1,3}])
for x in pairs:
 near=[y for y in pairs if len(x&y)==1]
 assert D(set(range(4))-x)==D(x)
 assert sum(map(D,near))==-2*D(x)
 assert sum(map(L,near))==4-2*L(x)
t,a,z=map(F,['.015','.9','.08'])
h,l,b,c=map(F,['.0002','.001','.0005','.0008'])
q=1-z
w=2*t/q
V=F('.329')
m=(1-b)*(1-l)**4
lam=1-F('1.5')*(c+2*h+2*l+b)
assert F('.325')+2*l+b<V
assert F(".028")**2<c and F(".015")*F(".12")*F(".225")<a*b
assert (F(3,8)/F('.41'))**2 < (1-w)**5
j=t/z
assert (1+j/2+j*j/2)**2*(1-j)>1
assert F('3.163')**2*(1-a)>1
assert t*t/(a*m*m)<w
def g(s):
 leak=3*h+6*h*h+b+s*(F('.15')**2/8+c)
 full=h*h+2*h*b
 return (t*(F('.12')*F('.923')*s*(1-F('.15')**2/8)*lam-leak)-t*t/(a*m*m)*V)/2-F('.41')*(t*t*2/q*(s+3*h+6*h*h+b)+(t*t/(a*m*m))**2*V)-t*t/2/z*leak-F('2.163')*full
G=g(F('.225'))
assert g(1)>G>0
fail=13/el(70000*G)+580000/el(20)+F(1,10**8)
print('gain ppb floor',int(G*10**9),'miss ppm ceiling',int(fail*10**6)+1)
assert fail<F('.05')
