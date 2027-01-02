from itertools import product
count=0
for a,b,c,d,e in product(range(-2,3),repeat=5):
    for x,y in ((1,0),(0,1),(1,1),(1,-1),(2,3)):
        R=a*x*x+b*x*y+c*y*y
        l=d*x+e*y
        assert x*(y*l)-y*R==-y*(R-x*l)
    def cubic(y):
        return y*(d+e*y)-y*(a+b*y+c*y*y)
    assert (8*(cubic(1)-cubic(-1))-(cubic(2)-cubic(-2)))==12*(d-a)
    count+=1
for a,b,c,d in product(range(-2,3),repeat=4):
    if a*d==b*c:
        continue
    for x,y in product(range(-2,3),repeat=2):
        u,v=x*x+y*y,x*y-y*y
        X,Y=a*x+b*y,c*x+d*y
        assert X*(c*u+d*v)-Y*(a*u+b*v)==(a*d-b*c)*(x*v-y*u)
print(count,"root factorizations and invertible coordinate grid passed")
