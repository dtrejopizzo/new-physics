from itertools import product
def mul(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
def diff(a,b):
    return [[x-y for x,y in zip(r,s)] for r,s in zip(a,b)]
def diag(a):
    return [a[i][i] for i in range(3)]
def trace(a):return sum(diag(a))
X=[[int(i!=j) for j in range(3)] for i in range(3)]
Y=[[0,1,0],[1,0,0],[0,0,0]]
assert trace(mul(mul(X,X),X))==6
assert any(any(row) for row in diff(mul(X,Y),mul(Y,X)))
for T,k in product([X,Y],range(3)):
    P=[[int(i==j==k) for j in range(3)] for i in range(3)]
    assert diag(T)==diag(diff(mul(P,T),mul(T,P)))==[0]*3
print('six probe commutator diagonals vanish, cubic trace',6)
for L in range(32,513):
    for N in [L,L+1,2*L-1,2*L,3*L+1]:
        b=(N+L-1)//L
        g=(N//b)//16*4
        assert g>=4 and 4*g<=L and N-b*4*g<16*b
print('budget checks',481*5)
