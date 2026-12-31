from fractions import Fraction as F
M=400000
tau=F(1,4000000)
def exp_bounds(x):
    term=s=F(1)
    for i in range(1,101):
        term*=x/i
        s+=term
    ratio=x/101
    assert 0<ratio<1
    return s,s+term*ratio/(1-ratio)
upper=exp_bounds(F(28))[1]
assert M/(upper+M)>tau
for B,L,a in [(60,512,F(1,2)),(29,16384,F(1,50))]:
    tail=(32/(a*L))**16
    cost=M*(tail+1/exp_bounds(B*(1-a))[0])
    assert cost<tau
    print(B,L,'risk surcharge in trillionths at most',-(-4*10**12*cost//1))
