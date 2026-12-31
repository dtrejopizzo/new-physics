from fractions import Fraction as F
def moment(n):
    return F(0) if n%2 else F(2,n+1)
# a=(1-t^2)^2. Integrate divided difference squared on [-1,1]^2.
terms=[(d-1-j,j,k) for d,k in [(2,-2),(4,1)] for j in range(d)]
inside=sum(c*f*moment(i+l)*moment(j+m) for i,j,c in terms for l,m,f in terms)
# Two orientations times integral of a^2 * [1/(1-t)+1/(1+t)].
outside=4*sum(c*moment(2*j) for j,c in enumerate((1,-3,3,-1)))
A=moment(0)-2*moment(2)+moment(4)
coeff=(inside+outside)/32
print('action, interior, exterior, pi^4 times coefficient',A,inside,outside,coeff)
assert coeff>A*A/8
# Discrete spectral quadrant count for a diagonal Fourier kernel.
for h in range(1,81):
    assert sum(1 for x in range(-80,0) if x+h>=0)==h
print('80 crossing widths passed')
