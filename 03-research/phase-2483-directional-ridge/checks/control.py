from fractions import Fraction as F
assert 2+2*(-1)==0
for i in range(1,41):
    M=F(i+1)
    P=M+F(1,4)
    G=1-M/P
    z=F(i,7)
    xi=F(1,13)
    v=(z+xi)/P
    r=M*v-z
    assert r==-G*z+(1-G)*xi
    for j in range(1,21):
        noise=F((-1)**j,j+3)
        r=G*r+(1-G)*(xi-noise*v)
        v+=(z+xi-(M+noise)*v)/P
        assert r==M*v-z
s=F(1,4)
assert 2*s/(4*s+F(3,2))==F(1,5)
print('signed term, 800 recurrence steps and endpoint passed')
