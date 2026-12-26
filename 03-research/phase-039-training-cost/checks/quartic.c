/* Fourth moment of the ungrouped midpoint score. FGR1 interpolation with
   independent tangents per bright cell. Input units 10^-17, cost units 10^-12. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <inttypes.h>
#include <string.h>
typedef int64_t I;
typedef __int128 W;
#define N 8626
#define S 1024LL
#define U 1000000000000LL
#define R (100000LL*U)
#define DEN (100000LL*S*S)
#define CAP 29700000LL
typedef struct {I f[9];} Mat;
static Mat E[N],H[N],B[N];
static W T[9];
static I boxes,raw,coarse,top;
static void require(int x){if(!x)exit(3);}
static I mx(I a,I b){return a>b?a:b;}
static I ab(I a){return a<0?-a:a;}
static I ceildiv(W a,W b){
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

static I peak(I a,I b,I u){
    I z=ab(a-b);
    if(z>=4*u)return mx(a,b);
    return ceildiv((W)8*u*(a+b+2*u)+(W)z*z,16*u);
}
static I combine(I *v,I da,I db){
    I f[16];memcpy(f,v,sizeof(f));
    for(int j=0;j<4;j++){
        I h=j<2?da:db;
        I c=ceildiv(-T[j<2?1:2]*h*h,(W)DEN*1000000);
        for(int t=0;t<(8>>j);t++)f[t]=peak(f[2*t],f[2*t+1],c);
    }
    return f[0];
}
static void corners(Mat *m,I *v,int j,I da,I db){
    I u[4];
    for(int k=0;k<4;k++)u[k]=v[k]+((j>>k)&1?1:-1)*(k<2?da:db);
    *m=outer(u);
}
static int box(I *v,I w,int depth){
    boxes++;top=mx(top,depth);
    Mat m[16];I a[16];
    for(int j=0;j<16;j++){
        corners(m+j,v,j,w,w);
        W z=0;for(int i=0;i<9;i++)z+=T[i]*m[j].f[i];
        a[j]=ceildiv(z,(W)DEN*1000000);
        m[j].f[1]-=2*w*w;m[j].f[2]-=2*w*w;
    }
    if(combine(a,w,w)<0){raw++;return 1;}
    if(depth<2)return 0;
    for(int i=0;i<N-1;i++){
        W de=(W)2*w*w*(E[i].f[1]+E[i].f[2]);
        I cost[16];
        int keep=1;
        for(int j=0;j<16;j++){
            W mass=dot(E+i,m+j);
            if(5*mass<de){keep=0;break;}
            I p=(I)(mass/DEN);
            if(p<=0){keep=0;break;}
            W z=dot(H+i,m+j);
            I g=ceildiv(z<0?-z:z,DEN);
            if(g>24*p+1){keep=0;break;}
            I b=ceildiv((W)g*g,p);
            cost[j]=ceildiv((W)b*b,p)+ceildiv(-dot(B+i,m+j),DEN);
        }
        if(keep)for(int j=0;j<16;j++)a[j]+=cost[j];
    }
    if(combine(a,w,w)>=0)return 0;
    coarse++;return 1;
}
static void rec(I *v,I w,int depth){
    if(box(v,w,depth))return;
    require(w>=2);
    for(int j=0;j<16;j++){
        I u[4];for(int k=0;k<4;k++)u[k]=v[k]+(((j>>k)&1)?w/2:-w/2);
        rec(u,w/2,depth+1);
    }
}
static I readunit(void){
    I z;
    require(scanf("%" SCNd64,&z)==1 && z>=-80*R && z<=80*R);
    return z;
}
int main(void){
    for(int j=0;j<9;j++)T[j]=-(W)CAP*readunit();
    W total[27]={0};
    for(int i=0;i<N;i++){
        for(int f=0;f<3;f++)for(int j=0;j<9;j++){
            I v=readunit();total[9*f+j]+=ab(v);
            require(total[9*f+j]<=(f==2?(W)150*R:2*R));
            (f==0?E+i:f==1?H+i:B+i)->f[j]=v;
            if(f==2)T[j]+=(W)1000000*v;
        }

    }
    I v[4]={0};rec(v,S,0);
    require(15*boxes+1==16*(raw+coarse));
    printf("cap x 1e6 %"PRId64" boxes %"PRId64" leaves %"PRId64" depth %"PRId64" raw %"PRId64" tightened %"PRId64"\n",(I)CAP,boxes,raw+coarse,top,raw,coarse);
    return 0;
}
