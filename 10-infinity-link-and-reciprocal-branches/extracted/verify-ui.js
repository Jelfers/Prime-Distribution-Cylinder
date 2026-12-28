const fs=require('fs'),vm=require('vm'),assert=require('assert');
let calls=0;
const defaults={offset:'0',view:'35',elev:'29',map:'angular',mode:'none'};
const nodes={};
const ctx=new Proxy({}, {get(t,k){return t[k]||((...args)=>{assert(args.every(x=>typeof x!=='number'||Number.isFinite(x)),String(k));calls++;});},set(t,k,v){t[k]=v;return true;}});
for(const id of ['offset','view','elev','map','mode','offsetval','status','canvas','note'])nodes[id]={value:defaults[id],textContent:'',events:{},addEventListener(type,f){this.events[type]=f},getBoundingClientRect(){return{width:660,height:330}},getContext(){return ctx}};
const root={querySelector:s=>nodes[s.slice(4)],appendChild(){}};
const sandbox={document:{getElementById:()=>root,createElement:()=>({style:{},remove(){}})},getComputedStyle:()=>({color:'#666'}),window:{devicePixelRatio:1},console};
for(const file of ['inherited-pdc-core.js','inherited-lift.js','visual-ui.js'])vm.runInNewContext(fs.readFileSync(file,'utf8'),sandbox);
assert(nodes.status.textContent.includes('shared zero'));
function change(id,value){nodes[id].value=String(value);nodes[id].events[id==='map'||id==='mode'?'change':'input']()}
change('offset',90);assert(nodes.status.textContent.includes('linking number'));
change('offset',180);assert(nodes.status.textContent.includes('shared pole'));
change('map','rational');change('mode','damped');assert(nodes.note.textContent.includes('1,000'));
change('mode','squared');change('view',-160);change('elev',75);change('mode','none');change('offset',0);assert(nodes.status.textContent.includes('shared zero'));
assert(calls>10000);
console.log('PASSED: original/shared zero, 90° linked, 180° shared pole, both height maps, all three modes, camera rotation and elevation, finite canvas coordinates; '+calls+' mock rendering operations. Browser executable unavailable; real browser rendering not certified.');
