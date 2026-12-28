const fs=require('fs'),assert=require('assert'),P=require('./inherited-pdc-core.js');
const settings=[{opt:1,source:'ratios',layout:'baseline'}];
for(let opt=1;opt<=4;opt++)for(let source of ['ratios','reciprocal','both'])for(let layout of ['center','split','gates'])settings.push({opt,source,layout});
const rows=[],anchorRows=[],contactRows=[];
const eps=1e-12;let checks=0,maxSym=0,anchorChecks=0,contactChecks=0;
for(const spec of settings){
 const m=P.makeModel(spec.opt,spec.source,32,spec.layout);
 const samples=P.sample(m,24,1).filter(x=>x.q<1);
 let mismatch=0,anchorMismatch=0,nanchor=0,ratioFamily=0,ratioUpperZero=0,ratioLocalNonzero=0;
 for(const p of samples){
  const inv=P.rat(p.b,p.a);const a=P.lane(p,m.anchors,m.layout),b=P.lane(inv,m.anchors,m.layout);
  if(Math.abs(a-b)>eps)mismatch++;
  // The upper-lane (reciprocal-lift) and mean-lane rules both satisfy reciprocal phase symmetry.
  const upper=r=>P.lane(r.q>=1?r:P.rat(r.b,r.a),m.anchors,m.layout);
  const mean=r=>(P.lane(r,m.anchors,m.layout)+P.lane(P.rat(r.b,r.a),m.anchors,m.layout))/2;
  const e=Math.max(Math.abs(upper(p)-upper(inv)),Math.abs(mean(p)-mean(inv)));
  maxSym=Math.max(maxSym,e);assert(e<eps);checks++;
  if(p.anchor){nanchor++;anchorChecks++;if(Math.abs(a-b)>eps)anchorMismatch++;
   if(p.anchor.ratio&&p.anchor.family!==0){ratioFamily++;if(Math.abs(b)<eps)ratioUpperZero++;if(Math.abs(a)>eps)ratioLocalNonzero++;assert(Math.abs(b)<eps);}
   anchorRows.push({...spec,fraction:p.key,reciprocal:inv.key,kind:p.kind,local_lane:a,reciprocal_lane:b,upper_symmetric:upper(p),mean_symmetric:mean(p),local_swap_mismatch:Math.abs(a-b)>eps});
  }
 }
 rows.push({...spec,samples:samples.length,local_lane_swap_mismatches:mismatch,anchors:nanchor,anchor_mismatches:anchorMismatch,nonunit_ratio_anchors:ratioFamily,all_ratio_reciprocals_centered:ratioUpperZero,nonzero_ratio_anchor_lane:ratioLocalNonzero});
 if(spec.layout==='split'&&spec.source==='both'&&spec.opt===1){
  for(const r of P.axisContacts(m)){
   const p={...r,x:P.lane(r,m.anchors,m.layout)},a=P.coord(p,m,'full','anchor',1),b=P.coord(p,m,'full','anchor',-1);
   assert(P.radius(a,'full')<eps);const inv=P.rat(r.b,r.a),upper=P.lane(inv,m.anchors,m.layout);
   contactRows.push({contact:r.key,ordinary_magnitude:r.q,local_lane:p.x,reciprocal_lane:upper,orientation_shift_upper:Math.PI*upper/2,original_base_radius:P.radius(a,'full')});
   assert(a.every((x,i)=>Math.abs(x-b[i])<eps));contactChecks++;
  }
 }
}
const csv=(r)=>[Object.keys(r[0]).join(','),...r.map(x=>Object.values(x).join(','))].join('\n')+'\n';
fs.writeFileSync('fraction-reciprocal-coupling.csv',csv(rows));fs.writeFileSync('fraction-anchor-coupling.csv',csv(anchorRows));fs.writeFileSync('prior-axis-contact-revisit.csv',csv(contactRows));
let out={settings:rows.length,proper_fraction_checks:checks,local_swap_mismatches:rows.reduce((a,r)=>a+r.local_lane_swap_mismatches,0),anchor_checks:anchorChecks,local_anchor_swap_mismatches:rows.reduce((a,r)=>a+r.anchor_mismatches,0),symmetric_max_residual:maxSym,prior_axis_contacts:contactChecks,errors:0};
console.log(JSON.stringify(out,null,2));fs.writeFileSync('fraction-coupling-verification.json',JSON.stringify(out,null,2)+'\n')
