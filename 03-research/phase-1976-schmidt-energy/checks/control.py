from itertools import product
count=0
for s,x,y,b,c in product(range(1,6),range(6),range(6),range(-3,4),range(-3,4)):
    h=x*x+s*s*y*y
    e=(x*b-s*y*c)**2+(x*c-s*y*b)**2
    assert h*e==b*b*(x*x-s*s*y*y)**2+(h*c-2*s*x*y*b)**2
    assert (x+s*y)**2>=x*x+y*y and h<=s*s*(x*x+y*y)
    count+=1
for s in range(1,20):
    def energy(x,y):
        return 2*(x-s*y)**2
    assert energy(s,1)==0 and energy(1,-s)==2*(1+s*s)**2
print(count,'real-coordinate identities and 19 thermal pairs passed')
