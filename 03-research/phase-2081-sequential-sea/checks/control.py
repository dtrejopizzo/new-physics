from fractions import Fraction as F
def table(a,b,s,x,y,z):
    # F12=i*s, H12 has imaginary part y, diagonals x,z in scaled output coordinates.
    pair=a*b-s*s+a*z+b*x-2*s*y
    cells=[1-(a+x)-(b+z)+pair,a+x-pair,b+z-pair,pair]
    assert min(cells)>=0 and sum(cells)==1
    return cells
a,b=F(1,4),F(1,3)
count=0
for j in range(1,17):
    s=F(1,8*j)
    blank=table(a,b,s,0,0,0)
    assert a*b-blank[-1]==s*s
    for k in range(-8,9):
        y=F(k,128)
        x=z=F(1,16)
        p=table(a,b,s,x,y,z)
        assert (blank[-1]-p[-1]+a*z+b*x)/(2*s)==y
        count+=1
# A rank-one update and its opposite phase, identical singles.
for s in (0,F(1,8)):
    x=F(1,16)
    r=table(a,b,s,x,x,x);t=table(a,b,s,x,-x,x)
    assert sum(abs(u-v) for u,v in zip(r,t))/2==8*s*x
    print('sea',s,'pair-law TV',8*s*x)
print('inversions',count)
# Four-term bilinear recovery using nonnegative shifted rows.
for x in range(-8,9):
    for y in range(-8,9):
        assert (10+x)*(10+y)-(10+x)*10-10*(10+y)+100==x*y
