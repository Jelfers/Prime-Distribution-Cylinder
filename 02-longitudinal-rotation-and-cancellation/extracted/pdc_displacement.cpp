#include <bits/stdc++.h>
using namespace std;
using u64=uint64_t;using i64=int64_t;
struct Stats {
  u64 d[5]={}; // displacement -2,-1,0,+1,+2
  u64 center_center=0, same_comp=0, opposite_comp=0,mixed=0,unit=0,fail=0;
  u64 prime_cross[3]={}; // composite endpoints: 0, positive even, odd
  void record(int a,int b,uint32_t cross,bool isunit){
    int diff=b-a; d[diff+2]++;
    if(isunit)unit++;
    else if(!a&&!b)center_center++;
    else if(!a||!b)mixed++;
    else if(a==b)same_comp++;
    else opposite_comp++;
    if(a&&b){prime_cross[cross==0?0:(cross%2?2:1)]++;if((a==b)!=(cross%2==0))fail++;}
  }
  u64 total()const{return accumulate(d,d+5,0ULL);}
  u64 pure()const{return d[2];}
  u64 one()const{return d[1]+d[3];}
  u64 two()const{return d[0]+d[4];}
  i64 net()const{return 2*(i64)d[4]+(i64)d[3]-(i64)d[1]-2*(i64)d[0];}
};
void row(ostream& o,int k,const Stats &s){
 o<<k<<","<<s.total()<<","<<s.pure()<<","<<s.one()<<","<<s.two();
 for(int i=0;i<5;i++)o<<","<<s.d[i];
 o<<","<<s.center_center<<","<<s.same_comp<<","<<s.opposite_comp<<","<<s.mixed<<","<<s.unit<<","<<s.prime_cross[0]<<","<<s.prime_cross[1]<<","<<s.prime_cross[2]<<","<<s.fail<<","<<s.net()<<"\n";
}
int main(){
 auto begin=chrono::steady_clock::now();
 const int N=10000000, L=11000000, E=10000;
 vector<uint8_t> prime(L+1,1);prime[0]=prime[1]=0;
 for(int p=2;p*(i64)p<=L;p++)if(prime[p])for(int j=p*p;j<=L;j+=p)prime[j]=0;
 vector<int8_t> lane(L+1,0); vector<uint32_t> pc(L+1,0);
 int side=-1;bool inrun=false;
 for(int n=1;n<=L;n++){pc[n]=pc[n-1]+prime[n];if(prime[n]){if(inrun){side=-side;inrun=false;}}else if(n>1){lane[n]=side;inrun=true;}}
 const string header="shift,total,pure,one,two,minus2,minus1,zero,plus1,plus2,prime_prime,same_comp,opposite_comp,mixed,unit,comp_cross0,comp_cross_even_positive,comp_cross_odd,identity_failures,net_signed_displacement\n";
 ofstream o("fixed_shifts.csv"),e("early_window.csv"),l("late_window.csv"),a("exhaustive_additions_by_shift.csv");o<<header;e<<header;l<<header;a<<header;
 vector<int> shifts;for(int k=1;k<=128;k++)shifts.push_back(k);
 for(int k:{256,512,1000,1024,10000,100000,500000,1000000})shifts.push_back(k);
 u64 checks=0,failed=0; Stats all;
 for(int k:shifts){
   Stats s,early,late;u64 from[3]={},to[3]={};
   for(int n=1;n<=N;n++){
      int u=lane[n],v=lane[n+k];uint32_t cross=pc[n+k]-pc[n];
      s.record(u,v,cross,n==1);
      if(n<=1000000)early.record(u,v,cross,n==1);
      if(n>9000000)late.record(u,v,cross,false);
      from[u+1]++;to[v+1]++;
   }
   checks+=s.total();failed+=s.fail;
   row(o,k,s);row(e,k,early);row(l,k,late);
   if(k<=20||k==23||k==32||k==64||k==128||k>=256){
     double baseline=0;for(int i=0;i<3;i++)baseline+=(double)from[i]/N*((double)to[i]/N);
     cout<<"shift "<<k<<": "<<fixed<<setprecision(6)<<100.*s.pure()/N<<"% pure, "<<100.*s.one()/N<<"% one, "<<100.*s.two()/N<<"% two; independent baseline "<<100*baseline<<"% ; net "<<s.net()<<"\n";
   }
 }
 for(int k=1;k<E;k++){Stats s;for(int n=1;n+k<=E;n++){int u=lane[n],v=lane[n+k];uint32_t cross=pc[n+k]-pc[n];s.record(u,v,cross,n==1);all.record(u,v,cross,n==1);}row(a,k,s);}
 cout<<"EXHAUSTIVE_ADD n+k<= "<<E<<": ";row(cout,-1,all);
 cout<<"FIXED_SHIFT_CHECKS="<<checks<<" identity_failures="<<failed<<" pi(10m)="<<pc[N]<<"\n";
 // Compute cancellation midpoints from signed positions, not from a fitted curve.
 ofstream mid("cancellation_midpoints.csv");mid<<"period,magnitudes,circumference_positions,x_min,x_max,radius_min,radius_max,max_repeat_error,span_min,span_max,span_levels\n";
 for(int W:{23,97,257,1024}){
   constexpr int M=1000000;
   const double R=1, A=76, D=47, tau=2*acos(-1.);
   double xmin=1e99,xmax=-1e99,rmin=1e99,rmax=-1e99,repeat=0,spanmin=1e99,spanmax=-1e99;
   vector<array<double,3>> previous(W);set<int> unique;set<int> spans;
   for(int n=1;n<=M;n++){
     // use unwrapped angle for both signs; retain completed revolutions in n.
     const double th=tau*(n-1)/W;
     double xp=-A+D*lane[n], xn=A+D*(-lane[n]);
     double yp=R*cos(th),zp=R*sin(th),yn=R*cos(th),zn=R*sin(th);
     double x=(xp+xn)/2,y=(yp+yn)/2,z=(zp+zn)/2,rad=hypot(y,z);
     double span=sqrt(pow(xp-xn,2)+pow(yp-yn,2)+pow(zp-zn,2));
     xmin=min(xmin,x);xmax=max(xmax,x);rmin=min(rmin,rad);rmax=max(rmax,rad);
     spanmin=min(spanmin,span);spanmax=max(spanmax,span);spans.insert(lround(span));
     int residue=(n-1)%W;unique.insert(residue);
     if(n>W){auto q=previous[residue];repeat=max(repeat,sqrt(pow(x-q[0],2)+pow(y-q[1],2)+pow(z-q[2],2)));}
     previous[residue]={x,y,z};
   }
   mid<<W<<","<<M<<","<<unique.size()<<","<<setprecision(17)<<xmin<<","<<xmax<<","<<rmin<<","<<rmax<<","<<repeat<<","<<spanmin<<","<<spanmax<<",\"";
   for(int k:spans)mid<<k<<" ";mid<<"\"\n";
   cout<<"CANCELLATION period "<<W<<": "<<unique.size()<<" distinct angular residues, axial range ["<<xmin<<","<<xmax<<"], radius ["<<setprecision(17)<<rmin<<","<<rmax<<"], max cycle repeat error "<<repeat<<", spans:";for(int k:spans)cout<<" "<<k;cout<<"\n";
 }
 cout<<"elapsed "<<fixed<<setprecision(3)<<chrono::duration<double>(chrono::steady_clock::now()-begin).count()<<" seconds\n";
}
