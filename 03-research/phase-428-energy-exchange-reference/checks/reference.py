from fractions import Fraction as F
# Packed real Hermitian basis: diagonal, then Re, Im for 01,02,12.
probes=[]
for l,(i,j) in enumerate(((0,1),(0,2),(1,2))):
    for a in range(2):
        for sign in (-1,1):
            p=[F(0)]*9
            p[i]=p[j]=F(1,2)
            p[3+2*l+a]=F(sign,2)
            D=[2 if k in (i,j) else -4 for k in range(3)]+[0]*6
            D[3+2*l+a]=6*sign
            probes.append((p,D))
weight=[1]*3+[2]*6
def inner(x,y):
    return sum(a*b*w for a,b,w in zip(x,y,weight))
for p,D in probes:
    assert inner(D,D)==96 and sum(D[:3])==0 and inner(p,p)==1
    assert all(D[k]==12*(p[k]-(F(1,3) if k<3 else 0)) for k in range(9))
for j in range(9):
    v=[F(i==j) for i in range(9)]
    for k in range(9):
        z=sum(inner(p,v)*D[k] for p,D in probes)/12
        assert z==v[k]-(F(1,3) if j<3 and k<3 else 0)
print('12 probes, 9 basis inversions, dual norm square 96')
# Verify first and second moments as affine identities in the contrast.
for contrast in (F(0),F(1)):
    probs=[(F(1)-contrast*x)/4 for x in (1,0,-1,0)]
    assert sum(probs)==1 and probs[0]-probs[2]==-contrast/2
    assert probs[0]+probs[2]==F(1,2)
M=50000
n=30000
mu=M*F(4,5)**2
assert (mu-n)**2/(2*mu)>60
B=F(22,7)**2/4
for tau,err in [(F(0),F(0)),(F(1,100),F(1,1000)),(F(1,20),F(1,100))]:
    risk=96*B**2*(F(1,2)+err)/n+12*(tau+2*B*err)**2+2/F(27,10)**60
    print('probe distance',tau,'pair mislabel',err,'upper millionths',-(-risk*10**6//1))
    if tau<=F(1,100): assert risk<F(1,8)
