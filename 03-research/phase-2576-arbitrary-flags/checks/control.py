from fractions import Fraction as F
a=F(4,5)
for m in (2,3):
    C=a*a*m/(128*(1-a*a))
    lower=1/(1+12500*C)
    ratio=F(185,100000)/lower
    print(m,lower,ratio)
    assert ratio<F(645 if m==2 else 966,1000)
    if m==2: assert lower==F(9,3134)
for r in range(1,65):
    for c in range(1,65):
        assert F(1,r+c)<=(F(1,r)+F(1,c))/4
P=[[F(1,3),F(1,3)],[F(1,3),0]]
R=list(map(sum,P))
X=[[P[i][j]/(R[i]+R[j]) for j in range(2)] for i in range(2)]
assert [sum(x*y for x,y in zip(X[i],P[1-i])) for i in range(2)]==[F(1,12),F(1,9)]
