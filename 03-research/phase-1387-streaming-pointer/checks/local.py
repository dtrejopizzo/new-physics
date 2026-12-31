from math import comb
for m in range(1,257):
    a=[m+1-abs(i) for i in range(-m-1,m+2)]
    assert sum((x-y)**2 for x,y in zip(a,a[1:]))==2*(m+1)
    assert sum(x*x for x in a)==(m+1)**2+m*(m+1)*(2*m+1)//3
for t in range(1,257):
    k=t//2
    assert comb(t,k)**2*(k+1)<=4**t
    assert all(comb(t,j)==comb(t,t-j) for j in range(k+1))
print('256 clock norms and 256 binomial bounds with reflection')
