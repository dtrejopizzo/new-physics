from fractions import Fraction as F
from math import factorial,comb
N=100000
R=F('.12'); eta=F('.5'); p=F('.9'); a=p*eta**2
lower=4/(N*a/(2-eta)*(1+F(16,35)*R/(1-R))+24/R**2)
def expminus(x):
 return 1/sum(x**j/factorial(j) for j in range(60))
def variance(n):
 return 1/((n+1)*a)+3/((n+1)*(n+2)*a*a)+expminus(n*a)
h=F('.0002')
k=a/(a+4*h+4*h*h)
d=F('.24')
assert k-d>F('.75') and (d/k)**2<1-F('.96')**2
badtail=4*expminus(5000*a*(d*d/4-d**4/32))
phase=2*variance(5000)/((1+F('.96'))*F('.75')**2)+4*badtail
m=40
e=F(4,2**m)
risk=2*variance(45000)+R**2*((1-k)**2+phase)+4*R**2*2*e*N
print('lower floor, upper ceiling times 1e9',int(lower*10**9),int(risk*10**9)+1)
print('phase chord risk ceiling ppm',int(phase*10**6)+1)
print('normalized width',8*(m+1))
assert risk<F('.000225')<lower
assert F(4**m,comb(2*m,m))<16
assert 8*F(9,4)<=18
assert 18*2*F(22,7)*(7*(m+1)+F(m,2))+18**3//2<38000
print('amplitude and derivative caps',18,38000)
