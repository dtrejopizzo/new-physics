from fractions import Fraction as R
n = 0
for k in range(71,101):
    c = R(k,100)
    lines = [(R(1,4),R(1,4)),(1/(6*c-2),(2*c-1)/(6*c-2))]
    vertices = [(0,R(1,4)),(R(1,3),R(1,3)),(c,R(1,2))]
    if c < 1:
        lines.append((1/(2*(1-c)),(1-2*c)/(2*(1-c))))
        vertices.append((1,1))
    for t,f in vertices:
        assert max(a*t+b for a,b in lines)==f
    for i in range(41):
        for j in range(i+1):
            x,y = R(i,40),R(j,40)
            if x+y>2*c:
                continue
            for a,b in lines:
                assert sum(max(0,a*z+b) for z in (x,y,-y,-x))<=1
                n+=1
assert R(70710,100000)**2 < R(1,2) < R(70711,100000)**2
print('30 vertex sets passed, spectral line checks',n)
print('balanced perfect-prediction loss strictly between 14.6445 and 14.6450 percentage points')
