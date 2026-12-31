from fractions import Fraction as Q
n=0
for i in range(1,5):
    m=Q(i,10)
    for j in range(11):
        for k in range(11):
            x,y=(1-m)*Q(j,10),m*Q(k,10)
            rows=sorted([(x,y),(1-m-x,m-y)],key=lambda z:z[0]-z[1],reverse=True)
            a,b=rows[0][0]-rows[0][1],rows[1][1]-rows[1][0]
            for h in range(11):
                e=Q(h,10)
                t=max(0,b)*min(1,e/(2*m))
                z=(t/a,t/b) if b>0 else (0,0)
                flag=[sum(r[l]*u for r,u in zip(rows,z)) for l in range(2)]
                assert sum(flag)<=e and flag[0]==flag[1]
                value=max(flag)+sum(max(r)*(1-u) for r,u in zip(rows,z))
                assert value<=1-min(e/2,m)
                if j==10 and k==0:
                    assert value==1-min(e/2,m)
                n+=1
print(n,'channel-prior-budget cases passed')
