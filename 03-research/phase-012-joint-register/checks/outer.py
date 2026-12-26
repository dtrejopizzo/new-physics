"""All capture planes. Endpoints integer units 1/Q. No numerical eigensolver."""
Q=10**8
e=8*Q//10
def upper(a,b):
    return -((-a)//b)

def verify(V,real=False,angular=False,limit=2000000):
    # Exclude common visibility >= V/Q
    todo=[(0,779*Q//1000,0,118*Q//1000,0,e,0,e)]
    count=0
    while todo:
        count+=1
        x,X,y,Y,a,A,b,B=todo.pop()
        X=min(X,e-a)
        Y=min(Y,e-b)
        A=min(A,e-x)
        B=min(B,e-y)
        x=max(x,y+2*V)
        Y=min(Y,X-2*V)
        if x>X or y>Y or a>A or b>B: continue
        if real:
            if a+b>e or A+B<e: continue
            a=max(a,e-B)
            b=max(b,e-A)
            A=e-b
            B=e-a
        d=X-y
        dl=max(2*V,x-Y)
        if angular:
            X1=779*Q//1000
            Y1=118*Q//1000
            h0=(dl+Y)*(X1-y)*(Y1-y)
            h1=X1*Y1*dl
            t0=(25*b-9*e)*h1-7*e*h0
            if t0>0 and t0*t0>576*e*e*h0*h1: continue
        s=2*a+2*b+x+y
        t=max(4*Q-4*e+x+y,4*Q-2*A-2*B-X-Y)
        base=Q*Q*d*d
        if max(s,t)**2*V*V>base: continue
        # c^2 in units of 1/Q^2
        u=min(A*B,(e-x-a)*(e-y-b))
        if u<=0: continue
        M0=b*b
        if b>=A:
            M0+=y*(b-A)*(x+a+b)//d
        else:
            M0-=upper(Y*(A-b)*(X+A+B),dl)
        M1=(Q-B)**2-upper(Y*max(0,B-a)*(2*Q-x-a-b),dl)
        def reject(zz,m):
            if m<=0: return False
            h=min(m,u)
            return h*X*Y*(base-zz*zz*V*V)<(m+h)**2*V*V*d*d
        if reject(s,M0) or reject(t,M1): continue
        box=[x,X,y,Y,a,A,b,B]
        if count>limit or max(X-x,Y-y,A-a,B-b)<=100:
            print("undecided",V,count,box)
            return False
        i=max((0,2,4,6),key=lambda j:box[j+1]-box[j])
        mid=(box[i]+box[i+1])//2
        lo=box[:]
        lo[i+1]=mid
        box[i]=mid
        todo.extend((lo,box))
    print('excluded visibility >=',V,'/',Q,'boxes',count)
    return True

# From JT4 use upper diagonal and upper absolute off-diagonal bounds.
# The weak ceiling also follows by testing the second rail with 1/20 of the first.
p,h,r=970095,45742,149443
if not 4*(p-40*h+400*r)*1000 < 5*401*118*10**6:
    raise ArithmeticError("weak ceiling")
if not (973750-p)*(973750-r)>45743**2:
    raise ArithmeticError("strong ceiling")
for j in (180,160,150,145,140,135,134,133,130):
    result=verify(j*100000)
    if not result and j>=134:
        raise ArithmeticError("failed global ceiling")
if not verify(13325000):
    raise ArithmeticError("refined bound")
print("conjugation invariant planes")
if not verify(9000000,True):
    raise ArithmeticError("real planes")
print("using sea compression on the two aperture signals")
for value in (13300000,13250000,13200000):
    decided = verify(value,angular=True)
    if not decided and value>=13250000:
        raise ArithmeticError("signal compression")
print("PASS global 0.1325 real 0.09")
