from fractions import Fraction as F
from itertools import product

# Modes 0..2 source, 3..5 bath. Each output includes 1/sqrt(2).
def apply(i,d,j):
    if (j>>i)&1==d:return 0,j
    return (-1)**(bin(j%2**i).count("1")),j^(1<<i)
def moment(rho,ops):
    z=0
    for (j,k),v in rho.items():
        for rows in product((0,3),repeat=len(ops)):
            a=j;s=1
            for (i,d),r in zip(reversed(ops),rows):
                sign,a=apply(i+r,d,a)
                s*=sign
                if not s:break
            if s and a==k:z+=s*v
    return F(z,2**(len(ops)//2))
def state(t,b,delta):
    P=F(1,4)-b*b+delta
    assert 0<P and (F(1,2)-P)**2-b*b>P*P
    pair={(0,0):P,(1,1):F(1,2)-P,(2,2):F(1,2)-P,(3,3):P,(1,2):b,(2,1):b}
    src={(0,0):F(1)} if t is None else {(i,j):u*v/(1+t*t) for i,u in [(1,1),(2,t)] for j,v in [(1,1),(2,t)]}
    return {(i+8*f+16*a,j+8*f+16*c):x*y/2 for (i,j),x in src.items() for (a,c),y in pair.items() for f in (0,1)}
op=[(0,1),(1,1),(1,0),(2,0)]
co=[(1,1),(2,1),(2,0),(1,0)]
hop=[(0,1),(1,0)]
tag=[(0,1),(2,1),(2,0),(1,0)]
def collide(rho,l):
    def flag(i):return (i>>1&1)*(i>>5&1)
    return {(i,j):v*(1 if flag(i)==flag(j) else l) for (i,j),v in rho.items()}
def odd(t,b,l,O):
    def read(u):
        return moment(collide(state(u,b,F(-1,64)),l),O)
    return (read(t)-read(-t))/2
for l in map(F,[-1,0,F(1,3),1]):
    for t,b in product([F(1,8),F(1,3)],[F(1,8),F(1,16)]):
        x=t/(2*(1+t*t))
        H=odd(t,b,l,hop)
        U=2*odd(t,b,l,tag)
        T=-odd(t,b,l,op)
        assert H-U==x/2 and U==x*l/2 and T==x*l*b/2
        g=F(4,5)
        assert g*U*g*b/2==g*g*T/2
    print(l,"four exact tag and exchange cases")
