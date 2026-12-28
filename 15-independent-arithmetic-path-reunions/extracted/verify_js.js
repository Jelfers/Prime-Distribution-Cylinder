const fs=require('fs'),assert=require('assert'),P=require('./inherited-paths.js'),R=JSON.parse(fs.readFileSync('js-spotchecks.json','utf8'));
const models={O:'original',A:'alternative_1',B:'alternative_2'};
const num=s=>{const [a,b]=String(s).split('/').map(Number);return a/(b||1)};
let count=0,maxPhase=0,maxGap=0;const cache=new Map();
function run(r,map,branch){
 const key=[r.pair,r.beta,r.op,r.a,r.b,map,branch].join('|');
 if(!cache.has(key))cache.set(key,r.pair.split('-').map(m=>P.make([num(r.a),0],[num(r.b),0],{model:models[m],op:r.op,map,beta:r.beta,branch,turn:'auto',wind:0})));
 const [a,b]=cache.get(key).map(p=>p.evalStep(num(r.t))),qd=Math.hypot(a.q[0]-b.q[0],a.q[1]-b.q[1]),phase=(b.f-a.f)/(2*Math.PI),pe=Math.abs(phase-num(r.phase_difference_turns)),gap=P.gap(a,b);
 assert(pe<1e-10,JSON.stringify({r,phase,pe}));
 assert((qd<1e-8*Math.max(1,P.mag(a.q),P.mag(b.q)))===r.q_same,JSON.stringify({r,qd}));
 assert((Math.abs(phase-Math.round(phase))<1e-10)===r.phase_equal,JSON.stringify({r,phase}));
 assert((gap<1e-9)===(r.q_same&&r.phase_equal),JSON.stringify({r,gap}));
 count++;maxPhase=Math.max(maxPhase,pe);if(r.q_same&&r.phase_equal)maxGap=Math.max(maxGap,gap);
}
for(const r of R)for(const map of ['rational','angular'])for(const branch of [1,-1])run(r,map,branch);
// Pure-imaginary operands turn through the same +/- pi/2 in every model.
// Four axis starts, both imaginary factors, five direct arithmetic operations.
let im=0;
for(let A of [[7,0],[-7,0],[0,7],[0,-7]])for(let B of [[0,4],[0,-4]])for(let op of ['add','subtract','multiply','raw_divide','true_divide'])for(let beta of [1,2]){
 const m=['original','alternative_1'].map(model=>P.make(A,B,{model,op,map:'rational',beta,branch:1,turn:'auto',wind:0}));
 const t=(14/50/(8/17))**beta;
 const [a,b]=m.map(p=>p.evalStep(t));
 if(op!=='true_divide')assert(P.gap(a,b)<1e-10);else assert(P.gap(a,b)>1e-4);
 im++;
}
const result={inherited_js_state_checks:count,extra_imaginary_axis_checks:im,max_phase_residual_turns:maxPhase,max_full_state_gap_at_exact_contacts:maxGap,errors:0};fs.writeFileSync('js-verification.json',JSON.stringify(result,null,2)+'\n');console.log(result);
