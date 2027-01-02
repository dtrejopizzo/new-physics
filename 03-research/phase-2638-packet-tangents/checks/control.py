from fractions import Fraction as F
J=[[0,0],[0,0]]
for g,p,t in [((1,1),F(1,3),F(1,2)),((1,-1),F(2,3),F(1,2))]:
    w=t/(p*(1-p))
    for k in range(101):
        s=F(k,100)
        eff=w*s-(w*s)**2/w
        assert eff==w*s*(1-s)<=w/4
        assert (eff==w/4)==(k==50)
        if k==50:
            for i in range(2):
                for j in range(2): J[i][j]+=eff*g[i]*g[j]
assert J==[[F(9,8),0],[0,F(9,8)]]
print("202 Schur checks; balanced J=(9/8)I; trace inverse=16/9")
