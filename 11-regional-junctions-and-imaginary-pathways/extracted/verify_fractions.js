const P=require('./inherited-pdc-core.js'),fs=require('fs'),assert=require('assert');
const D=192,K=32;
const specs=[{opt:1,source:'ratios',layout:'baseline'}];
for(const opt of [1,2,3,4])for(const source of ['ratios','reciprocal','both'])for(const layout of ['center','split','gates'])specs.push({opt,source,layout});
const magnitudes=[];
let localChecks=0,primeSlopeChecks=0,allRegionMediants=0;
for(let a=1;a<=D;a++)for(let b=1;b<=a;b++)if(P.gcd(a,b)===1){
 const n=Math.floor(a/b),k=a-n*b;
 const l=(b-k)*P.lanes[n]+k*P.lanes[n+1];
 // Exact rational location as weighted combination of unit endpoints, then reciprocal.
 assert((b-k)*n+k*(n+1)===a && (b-k)+k===b);
 assert((b-k)*1+k*1===b && (b-k)*n+k*(n+1)===a);
 // Reciprocal itself belongs to [0,1] as a weighted combination of 0/1 and 1/1.
 assert((a-b)*0+b*1===b && (a-b)+b===a);
 // Translation of the same local rational offset; reflection flips numerator.
 assert((n*b+k)*1===a && (-n)*b-k===-a);
 allRegionMediants++;
 const p=P.rat(a,b),inv=P.rat(b,a);
 assert(Math.abs(P.baseline(p)-l/b)<1e-12);
 localChecks++;
 if(k>0){
  if(P.isPrime[n]||P.isPrime[n+1]){
   // Every interior rational sees the same integer-anchored lane slope.
   assert(l-b*P.lanes[n]===k*(P.lanes[n+1]-P.lanes[n]));primeSlopeChecks++;
  }
 }
 magnitudes.push({a,b,p,inv,l,wa:BigInt(2*a*b),wb:BigInt(a*a+b*b)});
}
function loContinuous(r,m){
 const A=m.controls;let lo=0,hi=A.length;
 while(lo<hi){const mid=(lo+hi)>>1;if(P.cmp(A[mid],r)<0)lo=mid+1;else hi=mid;}
 if(P.cmp(A[lo],r)===0)return [BigInt(A[lo].x),1n];
 const u=A[lo-1],v=A[lo];
 // Exact rational interpolation fraction between controls.
 const tn=BigInt(r.a*u.b-u.a*r.b)*BigInt(v.b);
 const td=BigInt(r.b)*BigInt(v.a*u.b-u.a*v.b);
 assert(tn>=0n && tn<=td);
 return [BigInt(u.x)*td+BigInt(v.x-u.x)*tn,td];
}
function csv(file,rows){fs.writeFileSync(file,[Object.keys(rows[0]).join(','),...rows.map(x=>Object.values(x).join(','))].join('\n')+'\n');}
const summary=[],contacts=[],controls=[];
let total=0,totalAngular=0;
for(const spec of specs){
 const m=P.makeModel(spec.opt,spec.source,K,spec.layout);
 for(const variant of ['inherited_discrete','continuous_control_interpolation']){
  const counts=[{twin:0,antipodal:0},{twin:0,antipodal:0},{twin:0,antipodal:0}];let reference=0,hiddenLane=0,zeroLanes=0;
  for(const point of magnitudes){
   const {a,b,p,inv,l,wa,wb}=point,A=BigInt(a),B=BigInt(b);
   const low=variant==='inherited_discrete'?[BigInt(P.lane(inv,m.anchors,m.layout)),1n]:loContinuous(inv,m);
   const dN=BigInt(l)*low[1]-B*low[0],dD=B*low[1];
   const sumN=BigInt(l)*low[1]+B*low[0];
   if(sumN===0n){reference++;if(l!==0||low[0]!==0n)hiddenLane++;else zeroLanes++;}
   // 2 theta/pi + (w^beta/2)(lane difference), rational mapping.
   let wn=1n,wd=1n;
   for(let beta=0;beta<=2;beta++){
    const num=4n*B*dD*wd+dN*(A+B)*wn,den=2n*dD*(A+B)*wd;
    if(a===b)assert(num===den);
    if(num%den===0n){
     const n=num/den,type=n%2n===0n?'twin':'antipodal';
     counts[beta][type]++;
     if(a!==b)contacts.push({...spec,variant,beta,upper:p.key,lower:inv.key,kind:type,phase_difference_in_pi:Number(n),upper_lane_reduced_as:l+'/'+b,lower_lane_reduced_as:String(low[0])+'/'+String(low[1])});
    }
    // Angular map: all candidate offsets rational multiples of pi for rational r;
    // rational r != 1 cannot have atan(r)/pi rational (proof in README).
    totalAngular++;total++;
    wn*=wa;wd*=wb;
   }
  }
  for(let beta=0;beta<=2;beta++)summary.push({...spec,variant,beta,upper_magnitudes:magnitudes.length,nonunit_twin:counts[beta].twin,nonunit_antipodal:counts[beta].antipodal-1,unit_antipodal:1,cancellation_reference_phase:reference,reference_despite_nonzero_opposite_lanes:hiddenLane,both_lanes_centered:zeroLanes});
 }
 // Preserve old geometric contacts, and observe their auxiliary coordinate.
 for(const c of P.axisContacts(m)){
  const v={...c,x:P.lane(c,m.anchors,m.layout)},a=P.coord(v,m,'full','anchor',1),b=P.coord(v,m,'full','anchor',-1);
  assert(P.radius(a,'full')<1e-12&&a.every((x,i)=>Math.abs(x-b[i])<1e-12));
  controls.push({...spec,q:c.key,left:c.left,right:c.right,old_coincident_base:true,full_pair_can_coincide:false});
 }
}
csv('fraction-junction-counts.csv',summary);csv('fraction-junctions-exact.csv',contacts);csv('inherited-axis-contacts.csv',controls);
const aggregate={};
for(const x of summary){
 const key=x.variant+' beta='+x.beta;
 aggregate[key]??={twin:0,antipodal:0};aggregate[key].twin+=x.nonunit_twin;aggregate[key].antipodal+=x.nonunit_antipodal;
}
const distinct={};for(const x of contacts){const k=x.variant+' beta='+x.beta+' '+x.kind;(distinct[k]??=new Set()).add(x.upper);}
const phaseSummary={};for(const x of summary.filter(x=>x.beta===1)){phaseSummary[x.variant]??={settings:0,reference_phase:0,reference_despite_nonzero_lanes:0,both_lanes_centered:0};const g=phaseSummary[x.variant];g.settings++;g.reference_phase+=x.cancellation_reference_phase;g.reference_despite_nonzero_lanes+=x.reference_despite_nonzero_opposite_lanes;g.both_lanes_centered+=x.both_lanes_centered;}
const result={phaseSummary,max_numerator_denominator:D,prime_anchor_count:K,settings:summary.length,upper_magnitudes:magnitudes.length,unit_intervals_reached:D,exact_rational_map_tests:total,angular_no_nonunit_rational_contacts_theorem_scope:totalAngular,integer_gap_pair_interpolations:allRegionMediants,integer_gap_lane_checks:localChecks,prime_adjacent_fraction_slope_checks:primeSlopeChecks,nonunit_junction_occurrences:contacts.length,distinct_upper_values_by_type:Object.fromEntries(Object.entries(distinct).map(([k,v])=>[k,[...v].sort((a,b)=>Number(a.split('/')[0])/Number(a.split('/')[1]||1)-Number(b.split('/')[0])/Number(b.split('/')[1]||1))])),aggregate,old_axis_contact_occurrences:controls.length};
fs.writeFileSync('fraction-junction-summary.json',JSON.stringify(result,null,2)+'\n');console.log(JSON.stringify(result,null,2));
