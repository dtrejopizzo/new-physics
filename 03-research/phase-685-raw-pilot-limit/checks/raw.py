from fractions import Fraction as F
u=F(49,50)
c=F(43,125)*u**3
def root(lo,hi,t=F(1,4)):
    return [(c*lo**2-t,-t,0),(2*c*lo*hi-2*t,-2*t,0),(c*hi**2-t,-t,0)]
def back(poly,lo,hi,y):
    out=[[0,0,0] for _ in range(len(poly)+1)]
    for j,(e,p,h) in enumerate(poly):
        for i,s in ((j,lo),(j+1,hi)):
            out[i][0]+=(1-s)*e+s*p+u*u*s*y*h
            out[i][1]+=s*e+(1-s)*p
            out[i][2]+=u*(s*y*e+(1-s)*h)
    return out
def exclude(lo,hi,t=F(1,4)):
    todo=[root(lo,hi,t)]
    count=depth=0
    while todo:
        v=todo.pop()
        count+=1
        depth=max(depth,len(v)-3)
        if all(e<=0 and p+u*u*abs(h)<=0 for e,p,h in v):continue
        if len(v)>26 or not all(e+p<=0 for e,p,h in v):return False
        todo.extend(back(v,lo,hi,y) for y in (1,-1))
    return count,depth
assert c*F('.878')**2<F(1,4)
lo=F('.91916935176597')
hi=F('.91916935176598')
cert=exclude(F('.878'),lo)
assert cert
print('excluded through',lo,'nodes and max depth',cert)
v=root(hi,1)
for y in reversed([1,1,-1,-1]*7):
    v=back(v,hi,1,y)
assert all(e+p>0 for e,p,h in v)
print('28 signs work from',hi,'through 1')
s=F('.92')
assert exclude(s,s,F('.250695'))
for m in (6,8,12,20):
    e=p=F(1,2)
    h=0
    for y in ([1,1,-1,-1]*5)[:m]:
        e,p,h=(1-s)*e+s*(p+u*y*h),s*e+(1-s)*p,u*(s*u*y*e+(1-s)*h)
    prob=(e+p)*2/2**m
    win=F(1,2)+c*s*s*e/(e+p)
    assert win>F(3,4)
    print(m,'floors in billionths',prob*10**9//1,win*10**9//1)
q=1+F(16,3)*F('.000695')**2
assert q**50000<F('1.067')**2
