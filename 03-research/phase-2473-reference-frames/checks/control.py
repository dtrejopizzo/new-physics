from fractions import Fraction as F
for a in (-1,0,1):
    assert ((a-1)%3==0)==(a==1)
for i in range(1,100):
    s=F(i,200)
    p=max(4*s+F(3,2),2*s+2)
    assert p-2>=max(2*s,4*s-F(1,2))
    assert p/2-F(3,2)/2>=2*s
assert sum(F(j*j,2**j) for j in range(1,501))<6
assert sum(F(1,j*j) for j in range(1,501))<2
print('3 characters, 99 powers and two 500-term budgets passed')
