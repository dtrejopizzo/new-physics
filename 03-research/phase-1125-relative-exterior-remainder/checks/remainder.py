from fractions import Fraction as Q
p=Q(1,4)
for D in (8,16,32,64):
    lam=Q(1,2**D)
    a=lam*Q(1,8)**(D-1)
    assert a/lam**2==Q(8,2**(2*D))
    for x in (a,lam/8,lam):
        for y in (Q(-1,2),Q(0),Q(1,2)):
            # F on a tail and one occupied register. Invert I-G-pP directly.
            u,v,w=1+x,x*y,1+4*lam
            det=u*w-v*v
            i,j,k=w/det,-v/det,u/det-p
            delta=i*k-j*j
            gamma=p/(1-p*w)
            assert delta*det==1-p*w
            assert k/delta-1==x+gamma*v*v
            assert -j/delta==v*(1+gamma*w)
            assert i/delta-1==4*lam+gamma*w*w
            assert (k/delta-1)*(i/delta-1)-(-j/delta)**2==(1-i)*(1-k)/delta-j*j/delta
    print(D,"nine exact odds, determinant and exterior checks passed")
