from fractions import Fraction as F
J=[[0,-1,0,0],[1,0,0,0],[0,0,0,-1],[0,0,1,0]]
K=[[0,0,-1,0],[0,0,0,1],[1,0,0,0],[0,-1,0,0]]
def mat(fn):return [[fn(i,j) for j in range(4)] for i in range(4)]
def mul(a,b):return mat(lambda i,j:sum(a[i][k]*b[k][j] for k in range(4)))
def scale(x,a):return mat(lambda i,j:x*a[i][j])
def transpose(a):return mat(lambda i,j:a[j][i])
I=mat(lambda i,j:int(i==j))
for A in [J,K]:
    assert transpose(A)==scale(-1,A) and mul(A,A)==scale(-1,I)
assert mul(J,K)==scale(-1,mul(K,J))
for n in (1,2,4,16,256,4096):
    s=(1-(1-F(1,n))**2)*n/2
    def symbol(sign):return mat(lambda i,j:(1-s)*J[i][j]/2+sign*s*K[i][j])
    a,b=symbol(1),symbol(-1)
    assert mul(a,b)!=mul(b,a)
    assert mul(mul(transpose(J),a),J)==b
    assert mul(transpose(a),a)==scale(s*s+(1-s)**2/4,I)
    assert abs(a[0][2]-b[0][2])/2==1-F(1,2*n)
    print(n,s)
