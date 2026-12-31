from fractions import Fraction as F
from itertools import permutations
for c,d,r,h in [(F(24,25),F(7,25),F(5,6),F(3,5)),
                (F(4,5),F(3,5),F(1),F(3,5))]:
    assert c*c+d*d==1 and h*h+c*c*r*r==1
    assert (2*(1-d)*r*r==1 if d<=F(1,2) else r==1)
    S=h+1+r*d+r
    a,b,g,f=(z/S for z in (h,1,r*d,r))
    slope=-c*c/a+d*d/g+1/f
    assert a+b+g+f==1 and a<=b and g<=f
    assert slope==0 if r<1 else slope>=0
    for x in (0,F(1,3),r*r,1):
        assert (1-c*c*x)/a+1/b+x*(d*d/g+1/f)<=S*S
    print('cosine',c,'worst radius',r,'fractions',a,b,g,f,'limit',S*S/(4*c*c))
# Six groups of one. Test the finite population identity in real coordinates.
pop=[(5,0),(4,3),(3,-4),(4,-3),(3,4),(5,0)]
# Signal x=(2-3i)/5. Coefficients apply to Y-xZ.
coef=[(10,0),(0,10),(-2,3),(-2,3),(-3,-2),(-3,-2)]
def means(a,b):
    return [2*a+3*b,2*b-3*a,5*a,5*a,5*b,5*b]
M=[means(*p) for p in pop]
def norm(a,b):return a*a+b*b
def lin(z):return norm(*(sum(v*w[k] for v,w in zip(z,coef)) for k in range(2)))
assert all(lin(row)==0 for row in M)
weights=[norm(*w) for w in coef]
total=count=0
for perm in permutations(M):
    z=[p[j] for j,p in enumerate(perm)]
    total+=lin(z)+sum(w*(625-v*v) for w,v in zip(weights,z))
    count+=1
rhs=F(0)
for w,col in zip(weights,zip(*M)):
    mu=F(sum(col),6)
    rhs+=w*(625-mu**2+(F(sum(v*v for v in col),6)-mu**2)/5)
assert F(total,count)==rhs
print('assignments',count,'linear variance',rhs/62500)
