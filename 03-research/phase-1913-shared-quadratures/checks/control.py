from fractions import Fraction as Q
for a,b,h in [(3,4,5),(5,12,13),(8,15,17),(7,24,25)]:
    x,y=Q(a,h),Q(b,h)
    axes=[(x,y),(-y,x)]
    assert x*x+y*y==1
    F=[[sum(u[i]*u[j]/2 for u in axes) for i in range(2)] for j in range(2)]
    assert F==[[Q(1,2),0],[0,Q(1,2)]]
    # E±=(I±xX±yY)/2 at the tracial center
    scores=[(x,y),(-x,-y)]
    contrasts=[sum(abs(u[i])/2 for u in scores) for i in range(2)]
    assert contrasts==[x,y]
    print('axis',x,y,'mixed trace',F[0][0]+F[1][1])
for n in (8,12,20,32):
    beta=Q(1,16*n)
    h=1-n*beta**2/4
    assert 2/h>2
    print('sites',n,'minimum-direction drop per eta',1/h)
