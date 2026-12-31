from fractions import Fraction as F
from itertools import permutations, combinations
G=list(permutations(range(4)))
I=G[0]
def step(g,j):
    return tuple(j+1 if x==j else j if x==j+1 else x for x in g)
todo={g:list(range(3)) for g in G}
tour=[]
def visit(g):
    while todo[g]:
        j=todo[g].pop()
        visit(step(g,j))
        tour.append(j)
visit(I)
tour.reverse()
seen=set()
g=I
for j in tour:
    seen.add((g,j))
    g=step(g,j)
assert g==I and len(seen)==len(tour)==72
print('forward bonds (left endpoints)', ''.join(str(j+1) for j in tour))
for j in range(3):
    for pair in combinations(range(4),2):
        if sum(x in (j,j+1) for x in pair)!=1: continue
        other=tuple(sorted(step(pair,j)))
        for g in G:
            def pull(v,p):
                a,b=map(v.index,p)
                return tuple(sorted((a,b))),1 if a<b else -1
            x,s=pull(g,pair)
            y,t=pull(g,other)
            u,h=pull(step(g,j),pair)
            v,k=pull(step(g,j),other)
            assert (u,v,h*k)==(y,x,s*t)
pi=F(22,7)
w=F(8192,144)
assert pi/w<F(56,1000) and pi**2/w**2<F(31,10000)
e=F(7,10)**3/6+F(1,10)/4
u=e**2
risk=(F(24,47500)+u**2)/(1-u)**2+F(2,10**6)
print('sector error',e,'upper risk millionths',-(-risk*10**6//1))
assert risk<F(562,10**6)
