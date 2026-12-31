from fractions import Fraction as F
# Signed circular Fourier radii with K and d scaled out
r={1:F(1),2:F(-1)}
energy=sum(x*x for x in r.values())
primitive=sum(x*x/n**2 for n,x in r.items())
area=-sum(x*x/n for n,x in r.items())
assert (energy,primitive,area)==(2,F(5,4),F(-3,2))
# K/(2pi)=j, solve the two-bin power bound
for j in range(2,102):
    m=F(3,4*j*j-1)
    assert m+(1-m)/(4*j*j)==F(1,j*j)
    assert m>F(3,4*j*j)
print('normalized moments',energy,primitive,area,'power inequalities',100)
