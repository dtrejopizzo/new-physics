from fractions import Fraction as F
a=F(3,20)
def det(x,y,z):
    return sum(x[i]*(y[i-2]*z[i-1]-y[i-1]*z[i-2]) for i in range(3))
def coords(B,x):
    return [det(*(B[:i]+[x]+B[i+1:]))/det(*B) for i in range(3)]
def image(x):
    d=5*x[0]+x[1]-x[2]
    return [F(1),(2*x[1]+x[0])/d,(3*x[2]-x[0])/d]
H=[[F(1),a*i,a*j] for i,j in [(1,1),(-1,1),(-1,-1),(1,-1)]]
Y=list(map(image,H))
u,v=coords(H[:3],H[3]),coords(Y[:3],Y[3])
for i in range(-3,4):
    for j in range(-3,4):
        x=[F(1),a*i/3,a*j/3]
        w=coords(Y[:3],image(x))
        t=[sum(H[k][l]*w[k]*u[k]/v[k] for k in range(3)) for l in range(3)]
        assert [z/t[0] for z in t]==x
assert (F(50,10**7)**2)*(1+2/a**2)<F(1,1000)**2
print('49 exact frame inversions and perturbation margin OK')
