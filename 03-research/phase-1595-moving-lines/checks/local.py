from fractions import Fraction as Q
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def J(x):return tuple(t for i in range(0,len(x),2) for t in (-x[i+1],x[i]))
def plus(x,y):return tuple(a+b for a,b in zip(x,y))
def F(x):return (*x,0,0)
def G(x):return tuple(Q(k,5) for k in (*[3*i for i in J(x)],*[4*i for i in x]))
for i in range(-10,11):
 x=(1,i)
 for a,b in [(1,0),(0,1),(3,4),(4,-3)]:
    def T(x):return plus([a*k for k in F(x)],[b*k for k in G(x)])
    assert J(T(x))==T(J(x))
    assert dot(T(x),T(x))==(a*a+b*b)*dot(x,x)
    for j in range(4):
        for k in range(4):
            u,v=T(x),J(T(x))
            assert v[j]*v[k]-J(v)[j]*J(v)[k]==-(u[j]*u[k]-v[j]*v[k])
# Six points (1,t,t^2) with columns of degree 0 through 4
rows=[[Q(t**j) for j in [0,1,2,2,3,4]] for t in range(6)]
rank=0
for k in range(6):
 pivot=next((i for i in range(rank,6) if rows[i][k]),None)
 if pivot is None:continue
 rows[rank],rows[pivot]=rows[pivot],rows[rank]
 for i in range(rank+1,6):
    f=rows[i][k]/rows[rank][k]
    rows[i]=[a-f*b for a,b in zip(rows[i],rows[rank])]
 rank+=1
assert rank==5
print('quarter-turn tests',84,'conic rank',rank)
