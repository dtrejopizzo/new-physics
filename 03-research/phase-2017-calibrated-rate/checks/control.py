from fractions import Fraction as F
from math import comb, factorial as fac
for k in (2,4,8,16,32,64):
    # kth derivative of (x²−1)^(k+1)
    h={2*i-k:(-1)**(k+1-i)*comb(k+1,i)*fac(2*i)//fac(2*i-k)
       for i in range(k+2) if 2*i>=k}
    assert sum(h.values())==sum((-1)**i*c for i,c in h.items())==0
    def moment(j):
        return sum(F(2*c,i+j+1) for i,c in h.items() if (i+j)%2==0)
    assert all(moment(j)==0 for j in range(k)) and moment(k)!=0
    w=F(1,k*k)
    norm=2*(1-w+w/3)
    assert norm==2-F(4,3*k*k)
    assert 2/w/norm==k*k/(1-F(2,3*k*k))
    tail=F(8**(4*k)*fac(k),fac(3*k))
    if k==32:
        assert tail*k*k>=1
    if k==64:
        assert tail*k*k<1
    print(k,'moments zero, pilot rms squared',2/w/norm,'floor log2 factorial factor',tail.numerator.bit_length()-tail.denominator.bit_length()-(tail< F(2)**(tail.numerator.bit_length()-tail.denominator.bit_length())))
assert F(15,16)*(2-F(4,3)+F(2,5))==1
assert F(15,16)*4*F(2,3)==F(5,2)
for k in range(3,129):
    diag=sum(2*j+1 for j in range(k))
    off=sum((-1)**j*(2*j+1) for j in range(k))
    assert diag==k*k and off==(-1)**(k-1)*k
    assert diag-abs(off)==k*(k-1)
print('fixed pilot rms squared 5/2, endpoint eigenvalues checked k=3..128')
