from itertools import product
for x in range(16):
    terms = {}
    for r,s,t,u in product(range(2),repeat=4):
        if (r+s+t+u)%2 or (t+u-r-s)%3 != 2:
            continue
        y,sign=x,1
        for j,create in [(2*u,0),(1+2*t,0),(1+2*s,1),(2*r,1)]:
            if ((y>>j)&1)==create:
                break
            sign*=(-1)**bin(y% (1<<j)).count('1')
            y^=1<<j
        else:
            terms[y]=terms.get(y,0)+sign
    assert terms==({3:1} if x==12 else {})
print("16 columns verified: filtered operator maps 1100 to 0011 with sign +1 only")
