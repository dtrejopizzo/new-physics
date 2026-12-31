from fractions import Fraction as F
# Two-electron equal superposition on disjoint pairs, norm squared r before scaling.
# Reference row basis, no signal occupations in this check.
for r in (1,2,5,23,100):
    weights=[F(1,r)]*(2*r)
    assert sum(weights)==2
    first=0
    second=[max(weights[j],F(int(j==1),r)/weights[first])
            for j in range(1,2*r)]
    assert sum(second)==3-F(2,r)
    assert weights[first]*second[0]==F(1,r)
    print(r,sum(weights),sum(second))
# Elementary derivative constants in the analytic estimate
for M in range(1,201):
    g=2*M
    g2=4*M*M
    # prior-only derivative of child operator, next row fixed
    assert (2*M+g)<=4*M
    assert (2*M*M+4*M*g+g2)<=14*M*M
    assert 2*M+g<=4*M
