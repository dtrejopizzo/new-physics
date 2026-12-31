from itertools import product
g=[[4 if i==j else 1 for j in range(3)] for i in range(3)]
a=[[5 if i==j else -1 for j in range(3)] for i in range(3)]
assert [[sum(x*y for x,y in zip(row,col)) for col in a] for row in g]==[[18 if i==j else 0 for j in range(3)] for i in range(3)]
tests=0
for m in range(1,6):
    for l in range(1,4):
        for word in range(1,2**m):
            hits=sum(all(bin(row&word).count('1')%2==0 for row in rows)
                     for rows in product(range(2**m),repeat=l))
            assert hits==2**((m-1)*l)
            tests+=1
print('trine Gram inverse and',tests,'binary collision counts')
