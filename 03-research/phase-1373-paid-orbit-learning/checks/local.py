from fractions import Fraction as F
def law(h,r,a):
    branch=lambda u:min(u,u*u/(r*r)) if r else u
    return max(branch(h),branch(a))
count=0
for j in range(1,9):
    h=F(1,2**j)
    for r in [0,h,h*2,F(1,2),1]:
        for a in [0,h,h*2,F(1,2),1]:
            u=h+a
            g=u*u/(u+r*r)
            assert law(h,r,a)/2<=g<=4*law(h,r,a)
            for dr in [-2,-1,0,1,2]:
                for da in [-2,-1,0,1,2]:
                    R=max(0,r+dr*h)
                    U=h+max(0,a+da*h)
                    Q=1+max(abs(dr),abs(da))
                    assert U*U/(U+R*R)<=3*Q**4*g
                    count+=1
print('scale checks',count)
for m in range(101):
    q=F(m,100)
    assert q*(1-q)<=F(1,4)
print('drift ceiling attained at equal split',F(1,4))
