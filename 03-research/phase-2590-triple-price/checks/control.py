from fractions import Fraction as F
for p in (F(3,5),F(3,4),F(99,100)):
    b=F(16,25)
    x,y=b*(2*p-1),2*b*p*(1-p)
    A,B,C=2-y*y/2,x*y/2,2-x*x/2
    det=A*C-B*B
    vals=[]
    for i,j in [(1,0),(0,1),(1,1)]:
        U,V=2*(C*x*i-B*y*j)/det,2*(A*y*j-B*x*i)/det
        Z=(y*U-x*V)/2
        assert 2*U-y*Z==2*x*i and 2*V+x*Z==2*y*j
        vals.append((U*x*i+V*y*j)/2)
    assert vals[2]-sum(vals[:2])==-2*B*x*y/det
    for eta in (F(1,10),F(1)):
        w=eta**2/2
        J1=w**3*vals[0]
        J2=w**3*vals[1]+w*w*(1-w)*y*y/2
        assert w**3*x*x/2<=J1<=w**3*x*x
        assert w*w*y*y/2<=J2<=w*w*y*y
        assert w*w*eta>w**3
        N=F(8333,2)
        print(p,eta,'paid diagonal',N*J1,N*J2)
