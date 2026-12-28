#include <bits/stdc++.h>
using namespace std;
int main(){
 int N=10000000,L=11000000; vector<uint8_t> p(L+1,1);p[0]=p[1]=0;
 for(int i=2;i*(int64_t)i<=L;i++)if(p[i])for(int j=i*i;j<=L;j+=i)p[j]=0;
 vector<int8_t>s(L+1),B(L+1);int side=-1;bool run=false;
 for(int n=1;n<=L;n++){if(p[n]){if(run){side=-side;run=false;}}else if(n>1){s[n]=side;run=true;}B[n]=B[n-1]+((n&1)?-s[n]:s[n]);}
 vector<int> shifts;for(int k=1;k<=128;k++)shifts.push_back(k);
 for(int k:{256,512,1000,1024,10000,100000,500000,1000000})shifts.push_back(k);
 int glo=0,ghi=0;uint64_t checked=0,failed=0; ofstream out("weighted_displacement.csv");out<<"shift,min,max,final,identity_failures\n";
 for(int k:shifts){
  int w=0,lo=0,hi=0;uint64_t err=0;
  for(int n=1;n<=N;n++){int d=s[n+k]-s[n];w+=(n&1)?-d:d;lo=min(lo,w);hi=max(hi,w);int rhs=((k&1)?-1:1)*(B[n+k]-B[k])-B[n];if(w!=rhs)err++;}
  glo=min(glo,lo);ghi=max(ghi,hi);checked+=N;failed+=err;
  out<<k<<","<<lo<<","<<hi<<","<<w<<","<<err<<"\n";
  if(k<=8||k==23||k==30||k==128||k>=1000)cout<<"Shift "<<k<<" min "<<lo<<" max "<<hi<<" final "<<w<<" errors "<<err<<"\n";
 }
 cout<<"Total checked "<<checked<<" global ["<<glo<<","<<ghi<<"] errors "<<failed<<"\n";
}
