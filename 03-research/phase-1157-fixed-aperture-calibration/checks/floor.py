from fractions import Fraction as F
p=F(1,4)
for d in (1,2,3,5,8,16):
    m=d*d
    l=m+3
    k=l+d
    for q in (F(1,4*m),F(1,40*m)):
        a=3*p
        alpha=a+m*q/3
        for g in (F(0),F(1,200*k),F(1,100*k)):
            z=1-g
            def singleton(n):
                return p*z**(n-2),g*(z-p)*z**(n-2)
            h,e=singleton(l)
            b,c=singleton(d)
            eta=alpha*e+(1-alpha)*g*z**(l-1)
            r=(b+d*c)*((a-m*q)*h+3*(1-m)*eta)/(h*(b if d>1 else b+c))
            assert r==(1+(d>1)*d*g*(z-p)/p)*(a-m*q-3*(m-1)*g*(z-alpha*p)/p)
            assert r>=F(38,100)
            assert z**(l-2)*(l*z-alpha*p*(l-1))/k>=F(1,3)
print('36 exact branch ratios and empty slopes OK')
