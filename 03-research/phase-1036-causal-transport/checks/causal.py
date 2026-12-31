from fractions import Fraction as F
cases=0
for j in range(1,41):
    p=F(j,80)
    for m in range(1,31):
        v=[1-p*F(i,m) for i in range(m+1)]
        assert all(v[i+1]/v[i]>=1-p for i in range(m))
        assert sum((1-v[i+1]/v[i])*v[i] for i in range(m))==p
        assert sum((1-v[i+1]/v[i])*v[m]/v[i+1] for i in range(m))==p
        assert sum(p*p*F(i,m*m)/(v[i]*v[i+1]) for i in range(m))<=4*p*p
        for x in v:
            assert abs(1/x-1)<=2*p
            assert abs((1-p)/x**2-1)<=4*p
        cases+=1
print(cases,'exact finite partitions of survival and capture weights')
