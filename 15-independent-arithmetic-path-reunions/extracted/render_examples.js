const fs=require('fs'),P=require('./inherited-paths.js');
const M=['original','alternative_1','alternative_2'];
const specs=[{a:7,b:4,op:'multiply',t:119/200},{a:7,b:5,op:'multiply',t:91/125},{a:7,b:4,op:'true_divide',t:119/200}];
let data=[];
for (let spec of specs){
 const ts=[...new Set([...Array.from({length:301},(_,i)=>i/300),spec.t])].sort((a,b)=>a-b);
 const paths=M.map(model=>P.make([spec.a,0],[spec.b,0],{model,op:spec.op,map:'rational',beta:1,branch:1,turn:'auto',wind:0}));
 data.push({...spec,points:ts.map(t=>{const s=paths.map(p=>p.evalStep(t));return {t,q:s[0].q,phase:s.map(p=>p.f*180/Math.PI),gaps:[P.gap(s[0],s[1]),P.gap(s[0],s[2]),P.gap(s[1],s[2])]}})});
}
fs.writeFileSync('example-paths.json',JSON.stringify(data));
