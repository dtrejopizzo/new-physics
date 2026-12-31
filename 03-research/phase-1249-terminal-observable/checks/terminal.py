from fractions import Fraction as F
# Every allowed total weight, with the logical window of CC1248A.
full=[]
for q in range(70,3721):
    lo=max(0,q-2400)
    hi=min(q,1390)
    first=max(0,q-2330)
    last=min(q-70,1390)
    d=last-first+1
    m=hi-lo+1
    assert 1<=d<=m
    if d==m:
        full.append(q)
assert full==list(range(1460,2331))
# Discrete phase twirl. Summed roots select multiples of the grid size.
for d in list(range(2,24))+[1391]:
    for diff in range(1-d,d):
        assert ((diff+1)%(d+1)==0)==(diff==-1)
        if (diff+1)%d==0:
            assert diff in (-1,d-1)
            assert (diff+1)//d==int(diff==d-1)
# Example pairs of conjugate edge phases on the rational unit circle.
for k in range(101):
    t=F(k,100)
    x,y=(1-t*t)/(1+t*t),2*t/(1+t*t)
    assert x*x+y*y==1 and (x+x)/2==x
print('3651 sectors,',len(full),'full sectors. Fourier alias checks through 23 and at 1391.')
