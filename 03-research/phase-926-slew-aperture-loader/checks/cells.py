from fractions import Fraction as F
for m in (3,4,7,12,19):
    h=F(2,m)
    t=[-1+(j+F(1,2))*h for j in range(m)]
    inv=[]
    for x in t:
        c=[F(1)]
        for y in t:
            if x==y: continue
            c=[(a-y*b)/(x-y) for a,b in zip([0]+c,c+[0])]
        inv.append(c)
    for l in range(m):
        for k in range(m):
            assert sum(c[k]*x**l for c,x in zip(inv,t))==int(l==k)
    print(m,'cell moments exact')
