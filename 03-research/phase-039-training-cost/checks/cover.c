/* Finite chart cover. Integers on input are in units 10^-17.
   DP data have units 10^-12. No floating arithmetic. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <inttypes.h>
#include <string.h>
typedef int64_t I;
typedef __int128 W;
#define N 8626
#define NN 361
#define S 16384LL
#define U 1000000000000LL
#define R (100000LL*U)
#define DEN (100000LL*S*S)
#define CAP 95662LL
#define PRICE 30LL
#define FINE 30
typedef struct {I f[9];} Mat;
typedef struct {I p,g,r;} Cell;
static Mat E[N],H[N],B[N],Q;
static W T[9];
static I Y[N];
static Cell row[16][N];
static I d0[2*NN],d1[2*NN],plain[2*NN],hi[2*NN],lo[2*NN];
static I edge[NN][NN][3],dp[NN][2],tmp[NN][2];
static I boxes,raw,coarse,fine,priced,tests,top;
static void require(int x){if(!x)exit(3);}
static I mx(I a,I b){return a>b?a:b;}
static I ab(I a){return a<0?-a:a;}
static I ceildiv(W a,I b){
    W t=a/b+(a%b>0);
    require(t>=-8000000000000000000LL && t<=8000000000000000000LL);
    return (I)t;
}
static W dot(const Mat *m,const Mat *w){
    W a=0;for(int i=0;i<9;i++) a+=(W)m->f[i]*w->f[i]; return a;
}
static Mat outer(I *v){
    I a=v[0],b=v[1],c=v[2],d=v[3];
    Mat out={{S*S,a*a+b*b,c*c+d*d,2*a*S,-2*b*S,2*c*S,-2*d*S,2*(a*c+b*d),2*(b*c-a*d)}};return out;
}

/* Index t is the sum of the two grid indices. Collect linear prefixes
   in t at one gap, evaluated even for indices between grid midpoints. */
static void bins(int n,Cell *r,int m,I G,I gap,int sign,I *out){
    int l=2*m-1;
    memset(d0,0,l*sizeof(I));memset(d1,0,l*sizeof(I));
    for(int i=0;i<n;i++){
        I v=gap*(2*G*r[i].g+(m-1)*r[i].p)+2*sign*G*G*r[i].r;
        if(v<=0)continue;
        I k=gap*r[i].p;
        int end=v>=k*(l-1)?l-1:(int)(v/k);
        d0[end]+=v;d1[end]+=k;
    }
    I a=0,b=0;
    for(int t=l-1;t>=0;t--){a+=d0[t];b+=d1[t];out[t]=a-t*b;}
}
static void cross(int n,Cell *r,int m,I G,int sign){
    int index=1+sign;
    bins(n,r,m,G,0,sign,lo);
    for(int i=0;i<m;i++)edge[i][i][index]=lo[2*i];
    for(int start=0,end;start<m-1;start=end){
        end=start+1+start/2;
        if(end>=m)end=m-1;
        bins(n,r,m,G,end,sign,hi);
        for(int t=0;t<2*m-1;t++){
            I z=hi[t]-lo[t];
            d0[t]=z/(end-start)+(z%(end-start)>0);
        }
        for(int d=start+1;d<=end;d++)for(int j=d;j<m;j++){
            int t=2*j-d;
            edge[j][j-d][index]=lo[t]+d0[t]*(d-start);
        }
        memcpy(lo,hi,(2*m-1)*sizeof(I));
    }
}
static I upper(int n,Cell *r,I charge,int pay,int G,int A){
    int O=G*A,m=2*O+1;
    require(m<=NN && G<=30 && A<=6);
    I P=0,g=0,y=0,cost=0,gg=0,yy=0;
    for(int i=0;i<n;i++){
        P+=r[i].p;g+=r[i].g;y+=r[i].r;
        gg+=ab(r[i].g);yy+=ab(r[i].r);
        require(P<=20*U && gg<=20*U && yy<=U);
        I v=ab(r[i].g)-A*r[i].p;
        if(v>0)cost+=ceildiv((W)v*v,r[i].p);
    }
    bins(n,r,m,G,1,0,plain);
    for(int i=0;i<m;i++){
        I z=i-O,a=z*(2*G*g-z*P);
        dp[i][0]=a-pay*G*G*y;dp[i][1]=a+pay*G*G*y;
    }
    if(pay){
        cross(n,r,m,G,-1);cross(n,r,m,G,1);
        for(int j=0;j<m;j++)for(int i=0;i<=j;i++)edge[j][i][1]=(j-i)*plain[j+i];
    }
    for(int k=1;k<8;k++){
        for(int j=0;j<m;j++){
            I a=INT64_MIN,b=INT64_MIN;
            if(pay)for(int i=0;i<=j;i++){
                I *e=edge[j][i];
                a=mx(a,mx(dp[i][0]+e[1],dp[i][1]+e[0]));
                b=mx(b,mx(dp[i][1]+e[1],dp[i][0]+e[2]));
            }else for(int i=0;i<=j;i++)a=mx(a,dp[i][0]+(j-i)*plain[i+j]);
            tmp[j][0]=a;tmp[j][1]=b;
        }
        memcpy(dp,tmp,m*2*sizeof(I));
    }
    I best=INT64_MIN;
    for(int i=0;i<m;i++)best=mx(best,mx(dp[i][0],dp[i][1]));
    return ceildiv(4*(W)best+P,4*G*G)+cost+pay*charge;
}
static I peak(I a,I b,I u){
    I z=ab(a-b);
    if(z>=4*u)return mx(a,b);
    return ceildiv((W)8*u*(a+b+2*u)+(W)z*z,16*u);
}
static I combine(I *v,I da,I db){
    I f[16];memcpy(f,v,sizeof(f));
    for(int j=0;j<4;j++){
        I h=j<2?da:db;
        I c=ceildiv(-T[j<2?1:2]*h*h,DEN*100000LL);
        for(int t=0;t<(8>>j);t++)f[t]=peak(f[2*t],f[2*t+1],c);
    }
    return f[0];
}
static void corners(Mat *m,I *v,int j,I da,I db){
    I u[4];
    for(int k=0;k<4;k++)u[k]=v[k]+((j>>k)&1?1:-1)*(k<2?da:db);
    *m=outer(u);
}
static int box(I *v,I da,I db,int depth){
    boxes++;top=mx(top,depth);
    Mat m[16]; I a[16],f[16],charge=-PRICE*1017*(U/10000000);
    I D=2*da*da,F=2*db*db;
    for(int j=0;j<16;j++){
        corners(m+j,v,j,da,db);
        W z=0;for(int i=0;i<9;i++)z+=T[i]*m[j].f[i];
        a[j]=ceildiv(z,DEN*100000LL);
        m[j].f[1]-=D;m[j].f[2]-=F;
    }
    if(combine(a,da,db)<0){raw++;return 1;}
    if(depth<2)return 0;
    int n=0;
    for(int i=0;i<N;i++){
        int keep=1;
        W de=(W)D*E[i].f[1]+(W)F*E[i].f[2];
        for(int j=0;j<16;j++){
            W p=dot(E+i,m+j);
            if(p<=0 || 20*p<9*de){keep=0;break;}
            I pp=(I)(p/DEN),g=(I)(dot(H+i,m+j)/DEN);
            if(pp<1 || ab(g)>15*pp){keep=0;break;}
            row[j][n]=(Cell){pp,g,Y[i]};
        }
        if(!keep){charge+=ab(Y[i]);continue;}
        for(int j=0;j<16;j++)a[j]+=ceildiv(-dot(B+i,m+j),DEN);
        if(i==N-1){
            for(int j=0;j<16;j++)a[j]+=ceildiv((W)row[j][n].g*row[j][n].g,row[j][n].p);
            charge+=ab(Y[i]);
        }else n++;
    }
    int stage=0;
    for(int j=0;j<16;j++){
        tests++;
        /* Allow the truncation of every retained signed slope and price. */
        I base=a[j]+147*N;
        f[j]=base+upper(n,row[j],0,0,9,4);
        if(f[j]>=0){
            int pay=(charge<0 && depth>=5);
            stage=mx(stage,1+pay);
            f[j]=base+upper(n,row[j],charge,pay,pay?FINE:18,6);
        }
        if(f[j]>=0)return 0;
    }
    if(combine(f,da,db)>=0)return 0;
    if(stage==2)priced++;else if(stage)fine++;else coarse++;
    return 1;
}
static void rec(I *v,I da,I db,int depth){
    if(box(v,da,db,depth))return;
    require(depth<12 && da%2==0 && db%2==0);
    for(int j=0;j<16;j++){
        I u[4];for(int k=0;k<4;k++)u[k]=v[k]+((j>>k)&1?1:-1)*(k<2?da:db)/2;
        rec(u,da/2,db/2,depth+1);
    }
}
static I readunit(void){
    I z;
    require(scanf("%" SCNd64,&z)==1 && z>=-2*R && z<=2*R);
    return z;
}
/* Small independent enumerations check prefix endpoints, same-center sign
   changes and every interpolated edge against direct integer payoffs. */
static void selftest(void){
    Cell r[]={{9,-30,-4},{12,0,30},{23,-14,-21},{41,60,70},{35,120,-50},{24,-48,0}};
    const int n=6,G=3,A=2,m=13;
    (void)upper(n,r,-33,1,G,A);
    int strict=0;
    for(int j=0;j<m;j++)for(int i=0;i<=j;i++)for(int t=-1;t<=1;t++){
        I exact=0;
        for(int k=0;k<n;k++)exact+=mx(0,(j-i)*(2*G*r[k].g+(m-1-j-i)*r[k].p)+2*t*G*G*r[k].r);
        I v=edge[j][i][1+t];
        require(v>=exact && ((i!=j && t!=0)||v==exact));
        strict+=v>exact;
    }
    require(strict>0);
    require(peak(0,0,7)==7 && peak(-1,7,1)==7 && peak(4,0,2)==5);
}
int main(void){
    selftest();
    for(int j=0;j<9;j++){Q.f[j]=readunit();T[j]=-(W)CAP*Q.f[j];}
    I total[28]={0};
    for(int i=0;i<N;i++){
        for(int f=0;f<3;f++)for(int j=0;j<9;j++){
            I v=readunit();total[9*f+j]+=ab(v);
            require(total[9*f+j]<=2*R);
            (f==0?E+i:f==1?H+i:B+i)->f[j]=v;
            if(f==2)T[j]+=(W)100000*v;
        }
        I y=readunit();total[27]+=ab(y);require(total[27]<=R);
        Y[i]=(I)(((W)PRICE*y)/100000000);
    }
    I v[4]={0};rec(v,5*S/8,5*S/2,0);
    I leaves=raw+coarse+fine+priced;
    require(15*boxes+1==16*leaves);
    printf("cap x 1e5 %lld boxes %"PRId64" leaves %"PRId64" depth %"PRId64" tests %"PRId64" raw coarse fine priced %"PRId64" %"PRId64" %"PRId64" %"PRId64"\n",CAP,boxes,leaves,top,tests,raw,coarse,fine,priced);
    return 0;
}
