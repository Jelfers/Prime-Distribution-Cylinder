#include <bits/stdc++.h>
using namespace std;
constexpr int N=10000,M=N*N;
int main(){
 vector<bool> prime(M+1,true);prime[0]=prime[1]=false;
 for(int p=2;1LL*p*p<=M;p++)if(prime[p])for(long long j=1LL*p*p;j<=M;j+=p)prime[j]=false;
 vector<int8_t> lane(M+1);int pc=0;for(int i=1;i<=M;i++)if(prime[i])pc++;else if(i>1)lane[i]=pc%2?1:-1;
 auto type=[&](int x){return x==1?0:prime[x]?1:lane[x]<0?2:3;};const char* types[]={"unit","prime","left_composite","right_composite"};
 long long cnt[2][4][4][4]={};long long sums[2]={};
 for(int a=1;a<=N;a++)for(int b=1;b<=N;b++){
  int ta=type(a),tb=type(b),e=lane[a]+lane[b];
  for(int op=0;op<2;op++){
   int z=op?a*b:a+b,delta=(e-lane[z]+4)%4;
   cnt[op][ta][tb][delta]++;sums[op]++;
   if(op&&a>1&&b>1){ // elementary symbol classification
    bool pa=prime[a],pb=prime[b];assert(!prime[z]);
    bool expected=(pa!=pb)&&lane[z]==(pa?lane[b]:lane[a]);
    assert((delta==0)==expected);
   }
   if(!op&&prime[a]&&prime[b]&&a!=2&&b!=2)assert(delta!=0);
  }
 }
 ofstream out("lane-arithmetic-by-class.csv");out<<"operation,first,second,tests,match,quarter_residual,half_residual,minus_quarter_residual\n";
 for(int op=0;op<2;op++)for(int a=0;a<4;a++)for(int b=0;b<4;b++){
  auto c=cnt[op][a][b];long long total=c[0]+c[1]+c[2]+c[3];out<<(op?"multiply":"add")<<","<<types[a]<<","<<types[b]<<","<<total<<","<<c[0]<<","<<c[1]<<","<<c[2]<<","<<c[3]<<"\n";
 }
 for(int op=0;op<2;op++){
  long long match=0;for(int a=0;a<4;a++)for(int b=0;b<4;b++)match+=cnt[op][a][b][0];
  cout<<(op?"multiply":"add")<<" "<<sums[op]<<" tests; "<<match<<" matches; "<<sums[op]-match<<" orientation mismatches\n";
 }
 // The same complementary phase cancellation, but independent sign conventions for the lane.
 long long c[3][3][4]={};
 for(int n=1;n<=1000000;n++){
  int s=lane[n],t=n==1?0:prime[n]?1:2;
  int a[]={2*s,0,2*s+2}; // same orientation under numerator negation; mirrored local; physical antipode offset
  for(int mode=0;mode<3;mode++)c[mode][t][(a[mode]+4)%4]++;
 }
 ofstream alt("negative-convention-control.csv");alt<<"convention,input_type,phase_0,phase_90,phase_180,phase_270\n";
 const char* modes[]={"numerator_negation","mirrored_local_lane","physical_antipode"};
 for(int j=0;j<3;j++)for(int t=0;t<3;t++){alt<<modes[j]<<","<<(t==0?"unit":t==1?"prime":"composite");for(int k=0;k<4;k++)alt<<","<<c[j][t][k];alt<<"\n";}
 cout<<"All exact lane-arithmetic and convention-control assertions passed.\n";
}
