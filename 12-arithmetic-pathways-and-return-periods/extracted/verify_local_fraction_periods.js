const P=require('./inherited-pdc-core.js'),fs=require('fs'),assert=require('assert');
const specs=[{opt:1,source:'ratios',layout:'baseline'}];
for(const opt of [1,2,3,4])for(const source of ['ratios','reciprocal','both'])for(const layout of ['center','split','gates'])specs.push({opt,source,layout});
const gcd=(x,y)=>{x=x<0n?-x:x;y=y<0n?-y:y;while(y){let t=x%y;x=y;y=t;}return x;};
const period=(n,d)=>d/gcd(n,d);
function laneContinuous(r,m){
 const A=m.controls;let lo=0,hi=A.length;
 while(lo<hi){let j=(lo+hi)>>1;if(P.cmp(A[j],r)<0)lo=j+1;else hi=j;}
 if(P.cmp(A[lo],r)===0)return [BigInt(A[lo].x),1n];
 const u=A[lo-1],v=A[lo];
 const n=BigInt(r.a*u.b-u.a*r.b)*BigInt(v.b),d=BigInt(r.b)*BigInt(v.a*u.b-u.a*v.b);
 assert(n>=0n&&n<=d);return [BigInt(u.x)*d+BigInt(v.x-u.x)*n,d];
}
const mags=[];
for(let a=1;a<=192;a++)for(let b=1;b<=a;b++)if(P.gcd(a,b)===1){
 const n=Math.floor(a/b),k=a-n*b;
 mags.push({a:BigInt(a),b:BigInt(b),upperLane:[BigInt((b-k)*P.lanes[n]+k*P.lanes[n+1]),BigInt(b)],inv:P.rat(b,a),key:P.rat(a,b).key,isPrime:b===1&&!!P.isPrime[a],primeValue:a});
}
const rows=[],examples=[],aggregate={};let tests=0,reciprocalChecks=0;
for(const spec of specs){
 const m=P.makeModel(spec.opt,spec.source,32,spec.layout);
 for(const variant of ['inherited_discrete','continuous_controls']){
  const out=Array.from({length:3},()=>({branch_period_same:0,branch_period_different:0,different_with_equal_lanes:0,prime_upper_expected:0,prime_lower_expected:0,prime_lower_different:0,max_period:0n,max_at:''}));
  for(const {a,b,upperLane:[ln,ld],inv,key,isPrime,primeValue} of mags){
   const [rn,rd]=variant==='inherited_discrete'?[BigInt(P.lane(inv,m.anchors,m.layout)),1n]:laneContinuous(inv,m);
   let wn=1n,wd=1n;
   for(let beta=0;beta<=2;beta++){
    // phase turns of raw A/A: +b/(a+b) + w^beta*l_hi/2, -b/(a+b) + w^beta*l_lo/2
    const dp=2n*(a+b)*ld*wd,dm=2n*(a+b)*rd*wd;
    const np=2n*b*ld*wd+ln*(a+b)*wn,nm=-2n*b*rd*wd+rn*(a+b)*wn;
    const pp=period(np,dp),pm=period(nm,dm),c=out[beta];
    // Reciprocal swaps branches: phase turns differ by integral turns, same raw identity phase.
    assert((np-(-2n*a*ld*wd+ln*(a+b)*wn))%dp===0n);
    assert((nm-(2n*a*rd*wd+rn*(a+b)*wn))%dm===0n);
    tests++;reciprocalChecks+=2;
    if(pp===pm)c.branch_period_same++;else{
      c.branch_period_different++;
      if(ln*rd===rn*ld)c.different_with_equal_lanes++;
    }
    if(isPrime){
      assert(pp===BigInt(primeValue+1));c.prime_upper_expected++;
      if(pm===BigInt(primeValue+1))c.prime_lower_expected++;else {
        c.prime_lower_different++;
        if(examples.length<100&&primeValue<=13)examples.push({...spec,variant,beta,prime:primeValue,upper_lane:ln+'/'+ld,reciprocal_lane:rn+'/'+rd,upper_period:String(pp),complementary_period:String(pm)});
      }
    }
    if(pp>c.max_period){c.max_period=pp;c.max_at=key+' plus';}
    if(pm>c.max_period){c.max_period=pm;c.max_at=key+' minus';}
    wn*=2n*a*b;wd*=a*a+b*b;
   }
  }
  for(let beta=0;beta<=2;beta++){
   const c=out[beta];rows.push({...spec,variant,beta,magnitudes:mags.length,...c,max_period:String(c.max_period)});
   const id=variant+' beta='+beta;
   const d=aggregate[id]??={branch_period_different:0,different_with_equal_lanes:0,prime_upper_expected:0,prime_lower_expected:0,prime_lower_different:0};
   for(const k in d)d[k]+=c[k];
  }
 }
}
function csv(file,r){fs.writeFileSync(file,[Object.keys(r[0]).join(','),...r.map(x=>Object.values(x).join(','))].join('\n')+'\n');}
csv('local-fraction-period-counts.csv',rows);csv('local-fraction-prime-period-examples.csv',examples);
const result={settings:rows.length,reduced_upper_magnitudes:mags.length,exact_branch_period_pairs:tests,reciprocal_phase_checks:reciprocalChecks,aggregate,errors:0};
fs.writeFileSync('local-fraction-period-summary.json',JSON.stringify(result,null,2)+'\n');console.log(JSON.stringify(result,null,2));
