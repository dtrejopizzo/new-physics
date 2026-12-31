from fractions import Fraction as Q
b=Q(3,5)
eps=Q(1,256**2)
kappa=Q(1,4)
assert 1-b*b==Q(4,5)**2
x=(1-Q(4,5)*(1-2*eps))/2
z=(1+b)/256
assert x< Q(101,1000) and z==Q(1,160)
# h(p) <= p log2(e/p), e<3
assert 3/x<2**5 and 3/z<2**9 and 5*x+9*z<1-kappa
tail=Q(1)
for n in range(1,1001):
    tail-=Q(1,n*(n+1))
    assert tail==Q(1,n+1)
    k=(n**4).bit_length()-1
    assert 2**k<=n**4<2**(k+1)
    assert Q(1,k+1)<=Q(1,n.bit_length())
print("b=3/5: epsilon=1/65536, valid entropy price >= 1/4 bit")
print("1000 tail and dimension cases passed")
