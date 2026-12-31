from itertools import combinations,product
from fractions import Fraction as F
from collections import Counter

def graphs(n):
    rows=[((i,l),(j,k)) for i,j,k,l in combinations(range(n),4) if i+l==j+k]
    cnt=Counter()
    for (a,b),(c,d) in product(rows,repeat=2):
        for x,y in ((c,d),(d,c)):
            if set(a)&set(y) or set(b)&set(x):
                continue
            r=len(set(a+b)&set(x+y))
            for u,v in product((x,x[::-1]),(y,y[::-1])):
                e=dict(zip(a+b,u+v))
                cycles=sum(e[i]==i for i in e)+sum(i<j and e.get(j)==i for i,j in e.items())
                # cycles of length above two cannot occur inside a matched pair
                assert cycles<=r
                cnt[r,cycles]+=2
    return len(rows),cnt

def down(x):
    return int(x*1000000)
def up(x):
    return -(-x*1000000//1)
eps=F(1,10**13)
for n in range(4,15):
    q,cnt=graphs(n)
    trains=100000//n
    assert sum(F(k*2**c,16*1024) for (r,c),k in cnt.items() if r==4)==F(9*q,2048)
    for t in [F(95,100),F(98,100),F(11,100)]:
        base=q*t**8/2048
        second=sum(k*F(2**c,1024)*(t*t/2)**r*(t**4/8)**(4-r) for (r,c),k in cnt.items())
        joint=(second+eps*q*q/64)/(base**2*trains)
        passive=9/(trains*base*(F(25,32)+16*eps/t**8))
        print(n,q,trains,t,up(joint),down(passive),down(passive/joint))
    if n==8:
        print(sorted(cnt.items()))
a=F(1249,1250)
eta=F(999,1000)
for t,c in [(F(95,100),F(9,2)),(F(98,100),F(15,2))]:
    assert t/(eta*a-t)<c*c
    slew=c*619+c**3*343/2
    print("controls",t,7*c,slew,7*c+slew/100)
assert F(129318,10**6)*F(95,100)**2>F(114308,10**6)
