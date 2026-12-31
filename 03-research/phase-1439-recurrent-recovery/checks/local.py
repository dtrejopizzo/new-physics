from fractions import Fraction as F
# Sum over j>k of (j-k+1) 2^(k-j) is 3.
assert sum((i+1)*F(1,2**i) for i in range(1,65))==3-F(67,2**64)
a=F(1,8)
for i in range(65):
    u=a/4
    d=2*a if i else 0
    c=1-a-(a/2 if i else 0)
    assert c>=u+d and c+u+d<=2
    assert c+4*u+d/4==1
    assert 1-(c+2*u+d/2)==(a/2 if not i else 0)
    assert F(1,8**i)*u==F(1,8**(i+1))*2*a
print('geometric factor 3, root defect',a/2,'positive-tail balance through site 64')
