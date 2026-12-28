const fs=require('fs'),assert=require('assert'),P=require('./inherited-pdc-core.js');
const specs=[{opt:1,source:'ratios',layout:'baseline'}];
for(const opt of [1,2,3,4])for(const source of ['ratios','reciprocal','both'])for(const layout of ['center','split','gates'])specs.push({opt,source,layout});
const theta=(r,map)=>map==='angular'?2*Math.atan(1/r):Math.PI/(1+r);
const w=r=>2*r/(1+r*r),err=(a,b)=>Math.hypot(Math.cos(a)-Math.cos(b),Math.sin(a)-Math.sin(b));const PI=Math.PI;
const rows=[],examples=[],coincident=[];let total=0,maxRec=0,maxCancel=0,contactCount=0;
for(const spec of specs){
 const m=P.makeModel(spec.opt,spec.source,32,spec.layout),points=P.sample(m,24,1).filter(x=>x.q<1);
 for(const map of ['angular','rational'])for(const beta of [0,1,2]){
  let totalLocal=0,coinc=0,minDist=2,maxError=0,recError=0,anchors=0;
  for(const p of points){
   const r=p.q,invr=P.rat(p.b,p.a),l=P.lane(p,m.anchors,m.layout),lbar=P.lane(invr,m.anchors,m.layout),weight=w(r)**beta,c=PI/2*weight;
   // Use local lane on plus branch, reciprocal lane on minus branch. At reciprocal swap, lane roles exchange.
   const plus=theta(r,map)+c*l,minus=-theta(r,map)+c*lbar;
   const plusRec=theta(1/r,map)+c*lbar,minusRec=-theta(1/r,map)+c*l;
   const e=Math.max(err(plus+PI,minusRec),err(minus+PI,plusRec),err(plus,minusRec+PI),err(minus,plusRec+PI));
   assert(e<1e-12);recError=Math.max(recError,e);maxRec=Math.max(maxRec,e);
   // Cancellation between opposite signs with complementary branches -> shared even part.
   const ce=err(plus+minus,c*(l+lbar));assert(ce<1e-12);maxError=Math.max(maxError,ce);maxCancel=Math.max(maxCancel,ce);
   const sep=err(plus,minus);minDist=Math.min(minDist,sep);if(sep<1e-10){coinc++;coincident.push({...spec,map,beta,fraction:p.key,reciprocal:invr.key,local_lane:l,reciprocal_lane:lbar,plus_phase_rad:plus,minus_phase_rad:minus,chord_distance:sep});}
   if(Math.abs(l-lbar)>1e-12)totalLocal++;
   if(p.anchor)anchors++;
   if(spec.opt===1&&spec.source==='both'&&spec.layout==='split'&&p.anchor&&p.anchor.family!==0&&examples.length<400){
    examples.push({fraction:p.key,reciprocal:invr.key,map,beta,local_lane:l,reciprocal_lane:lbar,local_branch_shift_deg:c*l*180/PI,reciprocal_branch_shift_deg:c*lbar*180/PI,twin_distance:sep});
   }
   total++;
  }
  rows.push({...spec,map,beta,cases:points.length,anchors,original_lane_difference_cases:totalLocal,new_sampled_twin_coincidences:coinc,min_twin_chord_distance:minDist,raw_reciprocal_residual:recError,complementary_cancellation_residual:maxError});
 }
 if(spec.opt===1&&spec.source==='both'&&spec.layout==='split'){
  for(const r of P.axisContacts(m)){
   const p={...r,x:P.lane(r,m.anchors,m.layout)},a=P.coord(p,m,'full','anchor',1),b=P.coord(p,m,'full','anchor',-1);
   assert(P.radius(a,'full')<1e-12&&a.every((x,i)=>Math.abs(x-b[i])<1e-12));contactCount++;
  }
 }
}
const csv=r=>[Object.keys(r[0]).join(','),...r.map(x=>Object.values(x).join(','))].join('\n')+'\n';
fs.writeFileSync('fraction-branch-resolution.csv',csv(rows));fs.writeFileSync('fraction-anchor-examples.csv',csv(examples));fs.writeFileSync('fraction-twin-coincidences.csv',csv(coincident));
const summary={settings:rows.length,proper_fraction_cases:total,prior_conflict_cases:rows.reduce((s,r)=>s+r.original_lane_difference_cases,0),max_reciprocal_residual:maxRec,max_cancellation_residual:maxCancel,sampled_twin_coincidences:rows.reduce((s,r)=>s+r.new_sampled_twin_coincidences,0),prior_unchanged_axis_contacts:contactCount,errors:0};
console.log(JSON.stringify(summary,null,2));fs.writeFileSync('fraction-branch-verification.json',JSON.stringify(summary,null,2)+'\n');
