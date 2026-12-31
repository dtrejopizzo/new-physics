from fractions import Fraction as F
# squared minimum entry of H + i(I-H)
assert min((F(1,3)**2+(int(i==j)-F(1,3))**2) for i in range(3) for j in range(3))==F(2,9)
# labels, block rank, complement rank, particle count
l,r,s,n=3,2,4,2
cs2=4*r*s*n*n
comm2=2*cs2
assert comm2==256
bound=F(4,3)**2/(l*l*comm2)
assert bound==F(1,1296)>F('.000059')
# three integrated generator errors, norms <= 1
assert 3*F('.000019')<F('.000059')
assert 3*2*F('.003')**2<F('.000059')
print('passive label error >= 1/1296; three pulse TV budgets 57 or 54 per million')
