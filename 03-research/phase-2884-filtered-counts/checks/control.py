from fractions import Fraction as F
from itertools import product
p=F('.9');q=1-p
def margin(h,j,l,g):
    B=a*b+a*z+b*x
    filled=B*g*g+(a+x-B)*(h*h+l*l)+(b+z-B)*(j*j+l*l)+y*(h+j)*l
    delta=g-h-j
    vacuum=a*h+b*j+a*b*delta
    X=vacuum+h+b*delta
    Z=X+j-h
    tap=Z+(a-b)*delta/p
    empty=(1-x-z)*vacuum**2+p*z*tap**2+x*(X**2+l*l/q)+z*(q*Z**2+l*l)+y*(X+Z)*l
    assert (1-x-z)*vacuum+p*z*tap+x*X+q*z*Z+y*l==B*g+(a+x-B)*h+(b+z-B)*j+y*l
    return filled-empty
def test():
    vec=[[F(i==j) for i in range(4)] for j in range(4)]
    diag=[margin(*v) for v in vec]
    M=[[(margin(*(u+v for u,v in zip(vec[i],vec[j])))-diag[i]-diag[j])/2 for j in range(4)] for i in range(4)]
    for i in range(4):
        k=M[i][i]
        assert k>=0,(a,b,x,z,y,i,k)
        if not k:
            assert not any(M[i][i:])
            continue
        for j in range(i+1,4):
            for r in range(i+1,4):
                M[j][r]-=M[j][i]*M[i][r]/k
n=0
for a,b,x,z,y in product(*[[F(k) for k in pair] for pair in [('.79','.791'),('0','.001'),('0','.006'),('0','.2'),('-.07','.07')]]):
    test();n+=1
print('PSD vertices',n)
assert 4*F('.006')*F('.2')<F('.07')**2
assert F('.005')+F('.19')*(F('1e-9')/F('.79'))**2<F('.006')
print('rotation and coherence margins OK')
