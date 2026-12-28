#include <bits/stdc++.h>
using namespace std;
constexpr int MAXN=100000000, PATHN=10000000, CANCELN=1000000;
const long double PI=acosl(-1.L);
double w(double r){return 2*r/(1+r*r);}
int main(){
 vector<bool> prime(MAXN+1,true);prime[0]=prime[1]=false;
 for(int p=2;1LL*p*p<=MAXN;p++)if(prime[p])for(int64_t j=1LL*p*p;j<=MAXN;j+=p)prime[j]=false;
 ofstream f("rotation-by-cutoff.csv"),g("phase-path-by-cutoff.csv"),h("cancellation-by-mode.csv"),sample("prime-gap-samples.csv");
 f<<"N,prime_count,quarter_turns,net_quarter_turns,raw_completed_gap_variation_over_pi,amplitude_completed_gap_variation_over_pi,squared_completed_gap_variation_over_pi,last_prime,prime_count_recovered\n";
 g<<"N,mode,base_plus_lane_phase_variation,discrete_pair_path_length,net_phase_change,maximum_lane_phase_abs,last_lane_phase,completed_gap_bound\n";
 h<<"map,mode,prime_count,composite_count,unit_count,prime_zero_identity,composite_zero_nonidentity,composite_left_count,composite_right_count,max_cancel_error,max_reciprocal_error\n";
 sample<<"prime,next_prime,gap,traffic_sign,raw_variation_over_pi,amplitude_variation_over_pi,squared_variation_over_pi\n";
 vector<int> cut{10,100,1000,10000,100000,1000000,10000000,100000000};size_t ci=0;
 int pc=0,prev=0,lastp=0;long long turns=0,net=0,moves=0,gate_events=0;
 long double sums[3]={};
 long double tv[4]={},len[4]={},lastph[4]={},maxL[4]={};
 double lastt=atan(1.);
 for(int n=1;n<=MAXN;n++){
  int lane=0;
  if(prime[n]){
   pc++;
   if(n>=5){int p=lastp;double weight=w(p+1.);sums[0]+=1;sums[1]+=weight;sums[2]+=weight*weight;gate_events++;
    if(n<=101)sample<<p<<","<<n<<","<<n-p<<","<<(pc%2? -1:1)<<",1,"<<setprecision(17)<<weight<<","<<weight*weight<<"\n";
   }
   lastp=n;
  } else if(n>1)lane=pc%2?1:-1;
  if(n>1){int d=lane-prev;turns+=abs(d);net+=d;assert(abs(d)<=1);if(n>=4&&abs(d))moves++;}
  if(n>=4){assert(turns==2LL*pc-3-(prime[n]?1:0));assert(net==lane);assert((turns+3+(prime[n]?1:0))/2==pc);}
  if(n<=PATHN){
   double t=atan(double(n)),theta=PI-2*t,weight=w(n);
   // mode 0 control, mode 1 raw, mode 2 amplitude, mode 3 squared.
   double shifts[4]={0.,double(PI/2)*lane,double(PI/2)*lane*weight,double(PI/2)*lane*weight*weight};
   for(int j=0;j<4;j++){
    double ph=theta+shifts[j];
    if(n>1){tv[j]+=abs(ph-lastph[j]);len[j]+=hypotl(t-lastt,ph-lastph[j]);}
    lastph[j]=ph;maxL[j]=max(maxL[j],(long double)abs(shifts[j]));
   }
   lastt=t;
  }
  if(ci<cut.size()&&n==cut[ci]){
   f<<n<<","<<pc<<","<<turns<<","<<net<<","<<setprecision(18)<<sums[0]<<","<<sums[1]<<","<<sums[2]<<","<<lastp<<","<<((turns+3+(prime[n]?1:0))/2)<<"\n";
   if(n<=PATHN)for(int j=0;j<4;j++){
    const char* modes[]={"uncoupled","raw","amplitude","squared"};
    double wt=w(n),L[]={0.,double(PI/2)*lane,double(PI/2)*lane*wt,double(PI/2)*lane*wt*wt};
    g<<n<<","<<modes[j]<<","<<setprecision(18)<<tv[j]<<","<<len[j]<<","<<(lastph[j]-PI/2)<<","<<maxL[j]<<","<<L[j]<<","<<(j?PI*sums[j-1]:0)<<"\n";
   }
   ci++;
  }
  prev=lane;
 }
 assert(pc==5761455);
 // Actual cross-add denominators (phases) at +n and -n, complementary inherited branches.
 for(int map=0;map<2;map++)for(int mode=0;mode<4;mode++){
  int pnum=0,pid=0,comp=0,cid=0,left=0,right=0,unit=0;double maxerr=0,maxrec=0;int pcount=0;
  for(int n=1;n<=CANCELN;n++){
   int s=0;if(prime[n])pcount++;else if(n>1)s=pcount%2?1:-1;
   double theta=map?double(PI)*(1.-double(n)/(1.+n)):2.*atan(1./n);
   double rev=map?double(PI)*(1.-1./(1.+n)):double(PI)-2.*atan(1./n);
   double wt=w(n),scale=mode==0?0:mode==1?1:mode==2?wt:wt*wt;
   double L=double(PI/2)*s*scale;
   auto b1=polar(1.,theta+L),b2=polar(1.,-theta+L);
   auto a1=double(n)*b1,a2=-double(n)*b2;
   auto z=a1*b2+a2*b1;auto out=b1*b2;
   assert(abs(z)<1e-8);maxerr=max(maxerr,abs(out-polar(1.,2*L)));
   // For negative quotient raw reciprocal adds pi to denominator phase, swaps the two strands.
   maxrec=max(maxrec,abs(-polar(1.,theta+L)-polar(1.,-rev+L)));
   if(n==1)unit++;
   else if(prime[n]){pnum++;if(abs(out-complex<double>(1,0))<1e-14)pid++;}
   else{comp++;if(abs(out-complex<double>(1,0))>1e-14)cid++;if(s<0)left++;else right++;}
  }
  assert(pnum==78498&&pid==pnum&&comp==921501);
  if(mode==0)assert(cid==0);
  if(mode!=0)assert(cid==comp);
  assert(maxerr<1e-14&&maxrec<1e-14);
  const char* modes[]={"uncoupled","raw","amplitude","squared"};
  h<<(map?"rational":"angular")<<","<<modes[mode]<<","<<pnum<<","<<comp<<","<<unit<<","<<pid<<","<<cid<<","<<left<<","<<right<<","<<setprecision(17)<<maxerr<<","<<maxrec<<"\n";
 }
 cout<<"Sieve through "<<MAXN<<"; primes "<<pc<<", quarter-turns "<<turns<<", completed gaps "<<gate_events<<"\n";
 cout<<"Verified integer traffic identity at "<<MAXN-3<<" endpoints; coupled path samples through "<<PATHN<<"; complementary cancellation tests "<<8LL*CANCELN<<"\n";
 cout<<"All assertions passed.\n";
}
