from math import gcd
for D in range(3,129):
    for a in range(1,D):
        if 2*a==D:
            continue
        g=gcd(a,D)
        assert 3*g*((D//g)//2)>=D
    for R in (16,31,32,128,1024,4096):
        L=min(D,R//16)
        F=D*((D+L-1)//L)
        assert 16*L<=R and F*R<=D*R+32*D*D
    if D in (4,8,16,32,64,128):
        print(D,D*D,D,16*D)
