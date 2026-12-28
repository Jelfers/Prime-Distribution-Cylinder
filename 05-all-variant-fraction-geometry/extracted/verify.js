const fs=require('fs'),assert=require('assert'),P=require('./core.js');
const K=32,D=24,end=12,M=23, rows=[], points=[], eq=(a,b)=>a.every((x,i)=>Math.abs(x-b[i])<1e-9);
let coordinateChecks=0,integerChecks=0,symmetryChecks=0,anchorChecks=0,gateChecks=0;
const lopts=['center','split','gates'],sources=['ratios','reciprocal','both'];
const variants=[{opt:1,source:'ratios',layout:'baseline'}];
for(let opt=1;opt<=4;opt++)for(const source of sources)for(const layout of lopts)variants.push({opt,source,layout});
const viewList=[['flat','surface'],...['half','full','long'].flatMap(stage=>['surface','track','anchor'].map(method=>[stage,method]))];
const O1=P.makeAnchors(1,'ratios',K).sorted,O2=P.makeAnchors(2,'ratios',K).sorted,O3=P.makeAnchors(3,'ratios',K).sorted,O4=P.makeAnchors(4,'ratios',K).sorted;
assert.deepStrictEqual([...O3,...O4].sort(P.cmp).map(x=>x.key),O1.map(x=>x.key));
assert.deepStrictEqual(O1.filter(x=>x.pairIndex!==0).map(x=>x.key),O2.map(x=>x.key));
assert.deepStrictEqual([...P.lanes.slice(1,24)],[0,0,0,-1,0,1,0,-1,-1,-1,0,1,0,-1,-1,-1,0,1,0,-1,-1,-1,0]);
for(const v of variants){
 const model=P.makeModel(v.opt,v.source,K,v.layout),sample=P.sample(model,D,end),sub=sample.filter(p=>p.q<1);
 assert.strictEqual(sample.length,new Set(sample.map(p=>p.key)).size);
 assert(sample.every(p=>p.q>0&&p.q<=end&&Math.abs(p.x)<=1+1e-12));
 if(v.layout==='gates'){const C=model.controls;for(let i=1;i<C.length;i+=2){const m=C[i];assert(Math.abs(m.x)===1);gateChecks++;if(i+2<C.length){assert(C[i+2].x===-m.x);gateChecks++;}}}
 for(const [stage,method] of viewList){
  let frac=0,inside=0,minR=1,subFrac=0,subInside=0,subMinR=1,anchorCount=0,anchorInside=0;
  for(const p of sample){
   const a=P.coord(p,model,stage,method,1,M);coordinateChecks++;assert(a.every(Number.isFinite));
   if(p.b===1){assert(eq(a,P.surface(p.q,P.lanes[p.a],stage,1,M)));integerChecks++;}
   if(p.anchor&&(method==='anchor'||method==='surface'||stage==='flat')){assert(eq(a,P.surface(p.q,p.x,stage,1,M)));anchorChecks++;}
   if(stage==='full'||stage==='long'){
    const b=P.coord(p,model,stage,method,-1,M);coordinateChecks++;assert(b.every(Number.isFinite));
    assert(eq(b,stage==='long'?[-a[0],a[1],a[2]]:[-a[0],-a[1],a[2]]));symmetryChecks++;
   }
   if(stage!=='flat'&&p.b!==1){
    const rad=P.radius(a,stage);assert(rad<=1+1e-9);assert(rad>=-1e-9);
    frac++;minR=Math.min(minR,rad);if(rad<1-1e-9)inside++;
    if(p.q<1){subFrac++;subMinR=Math.min(subMinR,rad);if(rad<1-1e-9)subInside++;}
    if(p.anchor){anchorCount++;if(rad<1-1e-9)anchorInside++;}
   }
   if(v.opt===1&&v.source==='both'&&stage==='half'&&p.q<=1)points.push({layout:v.layout,method,q:p.q,x:p.x,kind:p.kind,a:a[0],b:a[1],z:a[2]});
  }
  rows.push({...v,stage,method,K,D,end,M,sample:sample.length,anchors:sample.filter(p=>p.anchor).length,frac,inside,minR,subFrac,subInside,subMinR,anchorCount,anchorInside});
 }
}
const csv=(r)=>[Object.keys(r[0]).join(','),...r.map(x=>Object.values(x).join(','))].join('\n')+'\n';
fs.writeFileSync('comparison.csv',csv(rows));fs.writeFileSync('cross-sections.csv',csv(points));
const summary={settings:rows.length,K,D,end,M,coordinateChecks,integerChecks,symmetryChecks,anchorChecks,gateChecks,errors:0};
const contactRows=[],contactCounts=[];let contactChecks=0;
for(const K of [8,16,32,64,128,256,512,1024])for(let opt=1;opt<=4;opt++)for(const source of ['ratios','both','reciprocal']){
 const model=P.makeModel(opt,source,K,'split'),contacts=P.axisContacts(model);
 contactCounts.push({K,opt,source,axisContacts:contacts.length});
 for(const q of contacts){
   const p={...q,x:P.lane(q,model.anchors,'split')};
   const a=P.coord(p,model,'full','anchor',1,23),b=P.coord(p,model,'full','anchor',-1,23);
   assert(P.radius(a,'full')<1e-12);assert(eq(a,b));contactChecks++;
   if(K===32&&source==='both')contactRows.push({K,opt,source,betweenA:q.left,betweenB:q.right,contact:q.key,magnitude:q.q,radius:P.radius(a,'full')});
 }
}
fs.writeFileSync('axis-contacts.csv',csv(contactRows));fs.writeFileSync('axis-contact-counts.csv',csv(contactCounts));
summary.exactContactChecks=contactChecks;
// The longitudinal signed midpoint is the same transverse coordinate as each sign.
// Surface points lie on a circle; coordinate chords trace a regular M-gon
// for q >= 1; M = 2 degenerates to a diameter.
const longitudinalRows=[];
const base=P.makeModel(1,'ratios',32,'baseline');
for(const M of [2,6,12,23,97]){
  let minSurface=1,minChord=1,periodErrors=0;
  for(let n=1;n<=M;n++)for(let k=0;k<=8;k++){
    const p=P.rat(n*8+k,8);p.x=P.baseline(p);
    for(const method of ['surface','track','anchor']){
      const a=P.coord(p,base,'long',method,1,M),b=P.coord(p,base,'long',method,-1,M);
      const mid=a.map((v,i)=>(v+b[i])/2);assert(Math.abs(mid[0])<1e-12);
      const r=P.radius(mid,'long');
      if(method==='surface')minSurface=Math.min(minSurface,r);else minChord=Math.min(minChord,r);
      const shifted=P.rat((n+M)*8+k,8);shifted.x=P.baseline(shifted);
      const sa=P.coord(shifted,base,'long',method,1,M),sb=P.coord(shifted,base,'long',method,-1,M);
      const sm=sa.map((v,i)=>(v+sb[i])/2);if(!eq(mid,sm))periodErrors++;
    }
  }
  assert(Math.abs(minSurface-1)<1e-9);assert(Math.abs(minChord-Math.cos(Math.PI/M))<1e-9);assert(!periodErrors);
  longitudinalRows.push({M,minSurface,minChord,predicted:Math.cos(Math.PI/M),periodErrors});
}
fs.writeFileSync('longitudinal-midpoints.csv',csv(longitudinalRows));
summary.longitudinalMidpointTests=longitudinalRows.length;
fs.writeFileSync('verification.json',JSON.stringify(summary,null,2));
console.log(JSON.stringify(summary,null,2));
console.table(rows.filter(r=>r.opt===1&&r.source==='both'&&r.stage==='half').map(({layout,method,sample,anchors,subInside,subFrac,subMinR,inside,frac,minR})=>({layout,method,sample,anchors,subInside,subFrac,subMinR,inside,frac,minR})));
console.table(rows.filter(r=>r.opt===1&&r.source==='both'&&r.stage==='long').map(({layout,method,subInside,subFrac,subMinR,inside,frac,minR})=>({layout,method,subInside,subFrac,subMinR,inside,frac,minR})));
