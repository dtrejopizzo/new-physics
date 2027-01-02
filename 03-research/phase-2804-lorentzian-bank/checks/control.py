from fractions import Fraction as F
short= [[-1142387, -5383950, -9848994, -9115043, -4140589, -1110782, -1701081, -1984635, -289785, 925527, 395725, -441443, -528860, -75542, 460854, 446231, -276668, -615847, 69006, 591579, 77295, -442112, -124210, 259252, 89701, -112499, -22809, 27812, -31849, 381], [225284, -5004114, -9543275, 468692, 17088882, 17591642, 1755153, -7862796, -2237498, 5081191, 3824722, -1328803, -3422062, -1366715, 2119337, 2748741, -658830, -2924786, -386475, 2339559, 801977, -1510493, -705764, 801669, 374989, -343971, -51765, 105667, -152099, -24717]]

raw=[]
for x in short:
    y=x[:]
    for k in (0,1):
        i=len(y)
        y.append(-sum(F((-1)**((i-j)//2)*(2*j+3)*x[j],2*i+3) for j in range(k,len(x),2)))
    assert all(sum((-1)**(j//2)*(2*j+3)*y[j] for j in range(k,len(y),2))==0 for k in (0,1))
    raw.append(y)
ij=[(0,0),(1,1),(0,1)]
def det(m):return m[0]*m[1]-m[2]**2
B=[[F(t,10**7) for t in v] for v in raw]
U=[[x+y for x,y in zip(v+[0,0],[0,0]+v)] for v in B]
S=[sum(x*y/(2*j+1) for j,(x,y) in enumerate(zip(U[i],U[k]))) for i,k in ij]
D=[sum(4*(2*j+3)*x*y for j,(x,y) in enumerate(zip(B[i],B[k]))) for i,k in ij]
C=[-2*sum(x*y for x,y in zip(B[i],U[k][1:])) for i,k in ij]
assert C[2]==-2*sum(x*y for x,y in zip(B[1],U[0][1:]))
assert det(S)>0 and S[0]>0
assert D[1]/S[1]-(C[1]/S[1])**2>F(5,16)*F(5)**4
w=15
M=[(F(5,16)*F(53,10)**4-w*w)*s-2*w*c-d for s,c,d in zip(S,C,D)]
assert min(M[:2])>0 and det(M)>0
print('clamped minimum b in (5, 5.3), upper witness omega=15')
assert 4*F(22,7)**2<F(5,16)*F(7,2)**4
print('Dirichlet b=3.5 feasible')
for b in (F(7,2),F(53,10)):
    L=65
    a=F(3,4)*b*b
    N=10**23
    assert 2*(9*b+L*b*b)*b*F(1,10**10)<F(65,10**7)
    assert 4*a*L/(9*N)<F(1,10**20)
    print(b,N)
