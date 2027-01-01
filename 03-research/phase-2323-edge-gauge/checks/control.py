from itertools import product
roots=((1,0),(0,1),(-1,0),(0,-1))
for m,x,y,p,q in product(range(4),repeat=5):
    assert (p+m-q-m)%4==(p-q)%4
    assert (-m*x+m*(x-y)+m*y)%4==0
    assert ((-m*x)+m*x)%4==0
    assert (m*(x+y))%4==(m*x+m*y)%4
print("phase and difference tuples",4**5)
for m in range(4):
    phases=[roots[(m*(x+y))%4] for x,y in product(range(2),repeat=2)]
    a,b=map(sum,zip(*phases))
    gap=16-a*a-b*b
    assert gap==sum(1-x*u-y*v for (x,y),(u,v) in product(phases,repeat=2))
    assert (gap>0)==(m!=0)
    print(m,gap)
