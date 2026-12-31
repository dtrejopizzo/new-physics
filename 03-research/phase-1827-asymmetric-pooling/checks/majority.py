"""Exact supplementary checks for small output ranks."""
from fractions import Fraction as F
from itertools import combinations_with_replacement
eta=F(4,5)
u=eta**2/2
v=eta*(1-eta)/2
B=u+u*u/(u+2*v)
assert B==F(8,15) and B/eta**2==F(5,6)
grid=[F(i,20) for i in range(21)]
count=0
for c,b,a in combinations_with_replacement(grid,3):
    w=a*b+a*c-b*c
    majority=a*b+a*c+b*c-2*a*b*c
    assert 0<=w<=majority<=1 and majority-w==2*b*c*(1-a)
    vals=[a*b,a*c,b*c]
    for i in range(3):
        z=[x if j==i else -x for j,x in enumerate(vals)]
        assert sum(z)>=-w and min(w+2*x-sum(z) for x in z)>=0
    count+=1
print('ordered spectra',count,'conditional directional cap',B)
for t in grid[1:-1]:
    for g in (0,min(t,1-t)):
        cost=g*g/(2*t*(1-t))+B*((1-t)-g*g/(1-t))
        assert cost<=B
for p in grid[11:-1]:
    q=1-p
    assert q*(p-F(1,2))/(p+F(1,4))<=p*(F(1,2)-q)/(q+F(1,4))
s=F(1,4)
r=(eta**2*s)**2*(1/(eta**2*s)+2/(eta/2-eta**2*s)+1/(1-eta+eta**2*s))
assert r/(2*eta**2)==F(25,72)
print('normalized rank two',r/(2*eta**2),'rank three',B/eta**2)
