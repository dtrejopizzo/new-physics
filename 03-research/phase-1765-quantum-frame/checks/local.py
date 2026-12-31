from fractions import Fraction as F
# Prior on four unit phasors matches the uniform circle through order two.
# Bell sector likelihoods (1 +/- v u x)/4, noninformative outer outcomes.
for q,u,v in [(F(1),F(1),F(1)),(F(4,5),F(99,100),F(9,10))]:
    for r in [F(1),F(1,2)]:
        a=u*r*r/2
        prior=[r,0,-r,0]
        def gain(scale,visibility):
            answer=F(0)
            for sign in [-1,1]:
                p=[scale*(1+sign*visibility*x)/4 for x in prior]
                answer+=sum(x*y for x,y in zip(prior,p))**2/sum(p)
            return q*answer
        joint=gain(F(1,4),u*v)
        separate=gain(F(1,2),u*v/2)
        assert joint==v*v*q*a*a/2==2*separate
        print(q,u,v,r,joint,separate)
