from fractions import Fraction as F
def radius2(z):
    return sum(a*a for a in z)
def mix(t):
    return (1-t,t/2)
x,y=mix(F(3,5)),mix(F(1))
assert radius2(x)==radius2(y)==F(1,4)
a,b=2*x[1],-2*x[0]
assert a*a+b*b==1
assert (1-(a*a-b*b))**2+(2*a*b)**2==F(8,5)**2
print('equal radius pair chord squared',F(8,5)**2)
for n in (5,10,25,50):
    grid=[mix(F(i,n)) for i in range(n+1)]
    pairs=[(i,j) for i in range(n+1) for j in range(i) if radius2(grid[i])==radius2(grid[j])]
    assert pairs and all(5*(i+j)==8*n for i,j in pairs)
    print(n,len(pairs),'aliased pairs')
for i in range(21):
    for j in range(21):
        z,w=(F(1,2),F(i,40)),(F(1,2),F(j,40))
        assert (z[1]-w[1])**2<=abs(radius2(z)-radius2(w))
print('endpoint tangent control matched')
