#include <stdio.h>
#include <stdlib.h>
int main(int c,char**v){long long N=atoll(v[1]);unsigned char*K=malloc(N+64);
K[0]=1;K[1]=2;K[2]=2;long long n=3,i=2;int s=1;
while(n<N){int len=K[i++];for(int j=0;j<len&&n<N;j++)K[n++]=s;s=3-s;}
fwrite(K,1,N,stdout);return 0;}
