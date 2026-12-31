from math import sin,cos,hypot
def rotate(M,i,j,x):
    a,b=cos(x),sin(x)
    M[i],M[j]=[a*u+b*v for u,v in zip(M[i],M[j])],[a*v-b*u for u,v in zip(M[i],M[j])]
def score(A,B,v):
    q=[]
    for row in B:
        r=row[:3]
        m,e,w=[sum(x*y for x,y in zip(r,t)) for t in A]
        q.append([v*m*z+(1-v)*sum(x*x*y*t for x,y,t in zip(r,A[0],u)) for z,u in zip([e,w],A[1:])])
    return sum(hypot(*(x-y for x,y in zip(q[i],q[i+1]))) for i in (0,2))/2
def run(v):
    A=[[int(i==j) for i in range(3)] for j in range(3)]
    B=[[int(i==j) for i in range(4)] for j in range(4)]
    for M,i,j,x in [(A,0,1,.8),(A,1,2,.4),(B,2,3,.7),(B,0,2,.4),(B,1,3,.3)]:
        rotate(M,i,j,x)
    best=score(A,B,v)
    for k in range(14):
        for _ in range(50):
            old=best
            for M in (A,B):
                for i in range(len(M)):
                    for j in range(i):
                        for x in (.4/2**k,-.4/2**k):
                            rotate(M,i,j,x)
                            s=score(A,B,v)
                            if s>best: best=s
                            else: rotate(M,i,j,-x)
            if best-old<1e-11:break
    print(v,best)
    if best>.64952:print([[round(z,4) for z in r] for r in A+B])
for v in (.68,.6,.5,.4):run(v)
