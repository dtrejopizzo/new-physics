from fractions import Fraction as Q
for j in range(-15,16):
    x=Q(j,16)
    val=sum(Q(1,16)/((1+k*x/2)/2) for k in [-1,1])
    assert val-Q(1,4)==x*x/(16-4*x*x)
n=16
low=sum(Q(1,4**(i+1)*(2*i+1)) for i in range(1,n+1))
high=low+Q(4,3)*Q(1,4**(n+2)*(2*n+3))
assert Q(1,48)<low<high<Q(1,40)
print('31 profile samples, curvature drop between',low,high)
