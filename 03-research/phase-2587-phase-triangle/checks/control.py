from fractions import Fraction as Q
from itertools import product,combinations
b=Q(4,5)**2
h=b/2
w=Q(1,2)
F=[[Q() for _ in range(2)] for _ in range(2)]
for flags in product(range(2),repeat=3):
    S=[i for i in range(3) if flags[i]]
    for ax in product(range(2),repeat=3):
        norm=0
        for s in product((-1,1),repeat=3):
            D=Q(1)
            g=[Q(),Q()]
            for i,j in combinations(S,2):
                t=h*s[i]*s[j]
                D+=t*(ax[i]==ax[j])
                for k in (1,2):
                    g[k-1]+=t*(ax[i]-ax[j])*((i==k)-(j==k))
            assert D>0
            norm+=D
            for i,j in product(range(2),repeat=2):
                F[i][j]+=g[i]*g[j]/(512*D)
        assert norm==8
f=w*w*(1-w)*h*h/2+w**3*h*h*(2-h)/(4*(1-h*h))
j=w*w*(1-w)*b*b/2+w**3*b*b/(2+b)
assert F==[[2*f,-f],[-f,2*f]] and j>f
print('F coefficient',f,'J coefficient',j,'fixed/quantum',f/j)
