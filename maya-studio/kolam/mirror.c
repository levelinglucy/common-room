// Mirror-curve (kolam / Lunda) enumerator. Maya studio, 1 Dec 2026.
// a x b dots, each internal edge midpoint in state X(0) cross, A(1) mirror along edge, P(2) mirror perpendicular.
// Prints, for each number of loops k, how many settings give k loops; separately for all 3 states and for A/P only.
// usage: ./mirror a b
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int a,b,N,par[4096];
static int fd(int x){while(par[x]!=x){par[x]=par[par[x]];x=par[x];}return x;}
static int un(int x,int y){x=fd(x);y=fd(y);if(x==y)return 0;par[x]=y;return 1;}
#define S(i,j,k) ((((i)*b)+(j))*4+(k))
enum{NE,NW,SE,SW};
int ne; int eu[200],ev[200],eh[200];
int main(int c,char**v){a=atoi(v[1]);b=atoi(v[2]);N=4*a*b;
  for(int i=0;i<a;i++)for(int j=0;j<b;j++){ if(j+1<b){eu[ne]=i;ev[ne]=j;eh[ne]=0;ne++;} if(i+1<a){eu[ne]=i;ev[ne]=j;eh[ne]=1;ne++;}}
  long long tot=1; for(int e=0;e<ne;e++)tot*=3;
  static long long cnt3[4096],cnt2[4096];
  int st[200]; memset(st,0,sizeof st);
  for(long long t=0;t<tot;t++){
    for(int x=0;x<N;x++)par[x]=x; int comps=N; int noX=1;
    for(int i=0;i<a;i++){ comps-=un(S(i,0,NW),S(i,0,SW)); comps-=un(S(i,b-1,NE),S(i,b-1,SE)); }
    for(int j=0;j<b;j++){ comps-=un(S(0,j,NE),S(0,j,NW)); comps-=un(S(a-1,j,SE),S(a-1,j,SW)); }
    for(int e=0;e<ne;e++){int i=eu[e],j=ev[e],s=st[e]; if(s==0)noX=0;
      if(eh[e]==0){int L=S(i,j,0)/4*4, R=S(i,j+1,0)/4*4;
        if(s==0){comps-=un(L+NE,R+SW);comps-=un(L+SE,R+NW);} else if(s==1){comps-=un(L+NE,L+SE);comps-=un(R+NW,R+SW);} else {comps-=un(L+NE,R+NW);comps-=un(L+SE,R+SW);} }
      else {int T=S(i,j,0), B=S(i+1,j,0);
        if(s==0){comps-=un(T+SW,B+NE);comps-=un(T+SE,B+NW);} else if(s==1){comps-=un(T+SE,T+SW);comps-=un(B+NE,B+NW);} else {comps-=un(T+SW,B+NW);comps-=un(T+SE,B+NE);} }
    }
    cnt3[comps]++; if(noX)cnt2[comps]++;
    for(int e=0;e<ne;e++){ if(++st[e]<3)break; st[e]=0; }
  }
  // all-X check
  for(int x=0;x<N;x++)par[x]=x;
  printf("a=%d b=%d E=%d total=%lld\n",a,b,ne,tot);
  printf("one loop, all 3 states: %lld (%.5f)\n",cnt3[1],(double)cnt3[1]/tot);
  printf("one loop, no crossings: %lld\n",cnt2[1]);
  printf("loops dist (3 states):"); for(int k=1;k<=a*b;k++) if(cnt3[k]) printf(" %d:%lld",k,cnt3[k]); printf("\n");
  return 0;}
