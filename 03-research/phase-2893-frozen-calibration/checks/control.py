from fractions import Fraction as F
tau,h,a,v,u=map(F,['.195','.99','.79','.14','.055'])
b=a*F('.19'); e=F(1,10**9)
assert (1-h)**2*u/(4*v)<h*(1-h)
S=10**22
def masses(n,p):
    i,j=p.numerator,p.denominator-p.numerator
    m=(n+1)*i//(i+j)
    w=[0]*(n+1)
    w[m]=S
    for k in range(m,0,-1):
        w[k-1]=w[k]*k*j//((n-k+1)*i)
    for k in range(m,n):
        w[k+1]=w[k]*(n-k)*i//((k+1)*j)
    return w,sum(w)
def tv(n,p):
    x,s=masses(n,p)
    y,t=masses(n,p*h)
    d=F(sum(abs(i*t-j*s) for i,j in zip(x,y)),2*s*t)
    err=F(n*(n+1),S)
    return d-err,d+err
from math import factorial
def lower_exp(x):
 return sum(x**j/factorial(j) for j in range(18))
N=80000
assert tv(20000,tau)[1]<F('.273')
delta=F('.0055')
assert lower_exp(5*(1-tau))>50
assert (delta+N*e)/F('.98')<F('.0057')
assert N*b==12008
assert N*(b+e)*(1-b)<10206
assert lower_exp(F(339**2,2*(10206+113)))>250
assert lower_exp(F(120**2,2*(12468+40)))>1/F('.57')
bad=F('.0057')+(delta+F('.008'))/F('.43')
t=F('.012')
z=(b+e)*(1-b)*t**2
x=N*z/(2*(1-z))
assert sum((-x)**j/factorial(j) for j in range(12))>F('.479')
assert lower_exp((t*t/2-t**4/24)*(F('.805')*11548-5))>1/F('.513')
assert 12468*t**3/5<F('.005')
assert (1-h)*(11548-5)*t-2*F('.005')>F('1.37')
assert (1-h)*12468*t+2*F('.005')<F('1.51')
w=F('1.37')/2
assert 1-w*w/2+w**4/24<F('.776')
c=F('.513');r=F('.776')
upper=c*(F('.273')+F('.727')*r)+bad
assert (1+c)/2-c*r<F('.5') and 1-c*r<1
assert upper<F('.479')-2*delta
print('bad probability ceiling ppm',int(bad*10**6)+1)
print('simulator cosine ceiling ppm',int(upper*10**6)+1)
print('required cosine floor ppm',int((F('.479')-2*delta)*10**6))
