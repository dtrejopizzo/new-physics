from fractions import Fraction as F
cases=0
for i in range(1,21):
    for j in range(1,21):
        x,y=i*i,j*j
        def L(a,b):
            return F(6,2*a+b)-F(3,a+2*b)
        a=L(x,y)*i/j
        assert a==L(y,x)*j/i==F(9*i*j,(2*x+y)*(x+2*y))
        for r,s in [(1,2),(-2,1),(1,0),(0,1)]:
            w=(i*r,j*s)
            u=(-w[1],w[0])
            comm=[[0,0],[0,0]]
            v=[r,s]
            roots=[i,j]
            mat=[[0,L(x,y)],[L(y,x),0]]
            for b in range(2):
                for c in range(2):
                    comm[b][c]=roots[b]*roots[c]*sum(mat[b][k]*v[k]*v[c]-v[b]*v[k]*mat[k][c] for k in range(2))
            for c in range(2):
                assert sum(u[b]*comm[b][c] for b in range(2))==a*(u[0]*w[1]+u[1]*w[0])*w[c]
            cases+=1
def mul(u,v):
    a,b,c,d=u
    e,f,g,h=v
    return (a*e-b*f-c*g-d*h,a*f+b*e+c*h-d*g,a*g-b*h+c*e+d*f,a*h+b*g-c*f+d*e)
q=(1,0,0,0)
for v in [(1,1,0,0),(1,0,0,1),(1,-1,0,0),(1,0,0,-1)]:
    q=mul(q,v)
assert q[0]==2 and sum(x*x for x in q)==16
print(cases,'weighted row tests and normalized spin trace 1/2')
