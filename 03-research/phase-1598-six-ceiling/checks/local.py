from fractions import Fraction as F
# X_t has rows (1,-t,0), (0,1,-t) and kernel (t^2,t,1).
# Common Gram is outer product of (1,-t,0), initial H=diag(1,0).
for i in range(1,101):
 t=F(1,i)
 for s in [0,t]:
    X=[[1,-s,0],[0,1,-s]]
    h=[1,s-t]
    g=[sum(h[k]*X[k][j] for k in range(2)) for j in range(3)]
    assert g==[1,-t,0]
    assert all(g[0]*r*r+g[1]*r+g[2]==0 for r in [0,t])
 assert 2*(t/8)**2==t*t/32 and 2*(t/4)/4==t/8
print('lifts',200,'loss checks',100)
