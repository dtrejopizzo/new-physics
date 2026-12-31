from fractions import Fraction as F
count=0
for n in range(2,14):
    for r in range(1,n):
        cuts=[1+i*(n-1)//r for i in range(r+1)]
        for mask in range(1<<(n-1)):
            hits=[next((j for j in range(a,b) if mask>>(j-1)&1),0)
                  for a,b in zip(cuts,cuts[1:])]
            if all(hits):
                path=[0]+hits+[n]
                assert max(b-a for a,b in zip(path,path[1:]))<=2*((n+r-2)//r)+1
            count+=1
for j in range(1,101):
    t=F(j,101)
    s,c=2*t/(1+t*t),(1-t*t)/(1+t*t)
    assert s*s+c*c==1 and (1-c)**2<=s*s
print(count,'mask/window cases and 100 isometry bounds')
