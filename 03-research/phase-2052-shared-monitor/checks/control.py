from fractions import Fraction as F
Q=10**70
def cheb(n,x):
    a,b=F(1),x
    for i in range(n):a,b=b,2*x*b-a
    return a
def bracket(g):
    if g==10:return (Q//2500,)*2
    t=cheb(9,F(1249,1250))
    a,b=0,Q//2500
    while b-a>1:
        m=(a+b)//2
        if cheb(10,1-F(2*m,Q))>t:a=m
        else:b=m
    return a,b
def up(x,y):return -(-x//y)
def dist(k):
    a=pow(249,k)*Q; b=pow(250,k)
    l,h=a//b,up(a,b)
    out=[]
    for i in range(151):
        out.append((l,h))
        l=l*(k-i)//(249*(i+1));h=up(h*(k-i),249*(i+1))
    return out
def cost(k,g):
    p,q=bracket(g)
    a,b=Q-q,Q-p
    l=pow(a,k-150)//Q**(k-151)
    h=up(pow(b,k-150),Q**(k-151))
    weights=[]
    for i in range(151):
        weights.append((l,h))
        l=l*a//Q;h=up(h*b,Q)
    weights.reverse()
    cells=[]
    dist_cache=dist(k)
    for i,(x,y) in enumerate(dist_cache):
        for j,(v,w) in enumerate(dist_cache[:i+1]):
            f=1 if i==j else 2
            cells.append((weights[i][0]+weights[j][0],weights[i][1]+weights[j][1],f*x*v,f*y*w,i,j))
    cells.sort()
    goal=19*Q**2
    lo=hi=0
    for L,H,x,y,i,j in cells:
        assert x>0
        mass=min(goal,20*x)
        lo+=L*mass
        hi+=H*mass+20*H*(y-x)
        goal-=mass
        if not goal:break
    assert goal==0
    # weak dual lower bound, dropping outside cells by nonnegative part
    low=19*Q**2*L-sum(20*y*max(0,L-l) for l,h,x,y,i,j in cells)-(Q**2-sum(x for l,h,x,y,i,j in cells))*20*L
    return low*10**12//(40*Q**3),up(hi*10**12,40*Q**3),(i,j)
for g,k in [(9,14109),(10,11428)]:
    floor=cost(k-1,g)
    ceiling=cost(k,g)
    print('gain tenths',g,'lower neighbor',k-1,floor,'minimum',k,ceiling)
    assert floor[0]>10**10 and ceiling[1]<10**10
    assert 2*k<=100000
