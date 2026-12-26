#include <inttypes.h>
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#define N 1536
static int32_t A[N][6];
static int64_t B[6][6];
static int64_t num=0;
static void search(int k, int x[6], int j, int m){
    if(k<6){
       if(k==j){x[k]=m; search(k+1,x,j,m); return;}
       for(int z=-m+(k<j);z<=m-(k<j);z++){x[k]=z;search(k+1,x,j,m);}
       return;
    }
    int64_t u=0;
    for(int r=0;r<N;r++){
       int s=0;
       for(int h=0;h<6;h++)s+=x[h]*A[r][h];
       u+=abs(s);
    }
    int64_t v=0;
    for(int h=0;h<6;h++)for(int r=0;r<6;r++)v+=B[h][r]*x[h]*x[r];
    if(v<=2625000||(__int128)u*u*1000000 > (__int128)996004*(v-2625000)*1000000000000LL)exit(6);
    num++;
}
int main(void){
 for(int i=0;i<N;i++)for(int j=0;j<6;j++)if(scanf("%" SCNd32,A[i]+j)!=1||A[i][j]<-10000000||A[i][j]>10000000)return 1;
 for(int i=0;i<6;i++)for(int j=0;j<6;j++)if(scanf("%" SCNd64,B[i]+j)!=1||B[i][j]<-3000000||B[i][j]>3000000)return 2;
 int x[6];
 for(int h=0;h<6;h++)search(0,x,h,8);
 if(num!=6373472)return 3;
 printf("checked %" PRId64 " rays\n",num);
 return 0;
}
