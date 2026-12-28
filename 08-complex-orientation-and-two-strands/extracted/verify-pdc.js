const fs=require('fs'),crypto=require('crypto'),assert=require('assert');
const P=require('./inherited-pdc-core.js'),L=require('./lift.js');
const same=(a,b)=>a.length===b.length&&a.every((x,i)=>x===b[i]);
const sha=p=>crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex');
const expectedSha='3f64ee3b93c6f329db67b349e338d5df6e3f92c839d02e78967b33733854e1d1';
const original='../pdc-all-fractions/core.js',originalAvailable=fs.existsSync(original);
assert.equal(sha('./inherited-pdc-core.js'),expectedSha);
if(originalAvailable)assert.equal(sha(original),expectedSha);
const prior=originalAvailable?require(original):P;
let baseChecks=0,orientedPointChecks=0,variants=0;
const settings=[{opt:1,source:'ratios',layout:'baseline'}];
for(let opt=1;opt<=4;opt++)for(let source of ['ratios','reciprocal','both'])for(let layout of ['center','split','gates'])settings.push({opt,source,layout});
for(const s of settings){
 const m=P.makeModel(s.opt,s.source,32,s.layout),old=prior.makeModel(s.opt,s.source,32,s.layout);
 for(const [stage,methods] of [['flat',['surface']],['half',['surface','track','anchor']],['full',['surface','track','anchor']],['long',['surface','track','anchor']]]) for(const method of methods){
  variants++;
  for(const p of P.sample(m,24,12)){
   for(const sign of (stage==='half'?[1]:[1,-1])){
    const xyz=prior.coord(p,old,stage,method,sign,23);
    const copied=P.coord(p,m,stage,method,sign,23);
    assert(same(xyz,copied));baseChecks++;
    const q=sign*p.q;
    for(const phi of L.phases(q,'angular','full')){
     const state=L.attach(P,q,copied,phi);
     assert(same(L.base(state),xyz));
     const {a,b}=state.pair;assert(Math.hypot(a[0]-q*b[0],a[1]-q*b[1])<1e-12);
     assert(Math.abs(Math.hypot(...a,...b)-1)<1e-12);orientedPointChecks++;
    }
   }
  }
 }
}
// Prior exact cancellation/axis contacts: chosen phase lifts separate old collisions,
// but orientation alone cannot separate ALL q signs if same phase is allowed.
const m=P.makeModel(1,'both',32,'split');
const contacts=P.axisContacts(m);let distinctWithChosenPhase=0,fullProjectionCollisions=0;
for(const q of contacts){
 const p={...q,x:P.lane(q,m.anchors,'split')};
 const a=P.coord(p,m,'full','anchor',1),b=P.coord(p,m,'full','anchor',-1);
 assert(P.radius(a,'full')<1e-12);assert(a.every((x,i)=>Math.abs(x-b[i])<1e-12));
 const A=L.attach(P,p.q,a,0),B=L.attach(P,-p.q,b,L.angle(p.q));
 assert(Math.hypot(...A.phase.map((x,i)=>x-B.phase[i]))>0);distinctWithChosenPhase++;
 const C=L.attach(P,-p.q,b,0);
 assert(same(A.phase,C.phase));fullProjectionCollisions++;
 // The full state and canonical complex pair still retain q sign distinctly.
 assert(A.q!==C.q);assert(Math.hypot(...A.pair.a.map((x,i)=>x-C.pair.a[i]))>0);
}
const info={byte_identical_inherited_core:expectedSha,original_file_available_for_comparison:originalAvailable,settings:variants,baseCoordinateChecks:baseChecks,orientedLiftChecks:orientedPointChecks,priorAxisContacts:contacts.length,selectedPhaseSeparations:distinctWithChosenPhase,collisionsIfSamePhaseAndOnlyBaseRetained:fullProjectionCollisions,errors:0};
fs.writeFileSync('pdc-lift-verification.json',JSON.stringify(info,null,2)+'\n');console.log(JSON.stringify(info,null,2));
