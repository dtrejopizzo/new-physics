"""Exact arithmetic in Q[sqrt(369)] for the two four-pole partitions."""
from fractions import Fraction as F
def add(x,y):
    return (x[0]+y[0],x[1]+y[1])
def mul(x,y):
    return (x[0]*y[0]+369*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def pair(k):
    return (F(k),F(0))
d=(F(25,8),F(1,8))
assert add(add(mul(pair(4),mul(d,d)),mul(pair(-25),d)),pair(16))==pair(0)
assert mul(pair(9),mul(add(d,pair(-1)),add(d,pair(-4))))==mul(add(d,pair(1)),add(d,pair(4)))
assert F((2-1)*(2-4),(2+1)*(2+4))==-F(1,9)
assert 369>7**2 and 25+7==4*8
for groups in [((0,),(2,),(1,3)),((2,),(3,),(0,1))]:
    G=[[sum(F(1,4*len(g)) for g in groups if i in g and j in g) for j in range(4)] for i in range(4)]
    assert sum(G[i][i] for i in range(4))==F(3,4)
    assert all(sum(G[i][k]*G[k][j] for k in range(4))==G[i][j]/4 for i in range(4) for j in range(4))
    print(groups,'4G idempotent, trace 3')
print('contrast cancellation exact')
