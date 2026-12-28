const assert=require('assert'),fs=require('fs'),vm=require('vm');
const defaults={q:'-5',mode:'closed',height:'angular',spin:'28',angle:'22',stage:'full',layout:'split',opt:'1',source:'both',method:'surface'};
const ids=['q','mode','height','spin','plus','minus','swap','neg','zeroi','phase','angle','angleval','state','torus','stage','layout','opt','source','method','pdc','base'];
const elements={},calls={};
for(const id of ids){
 const h={};const ctx=new Proxy({}, {get(t,k){if(k in t)return t[k];return (...args)=>{if(k==='arc'||k==='moveTo'||k==='lineTo')assert(args.every(Number.isFinite));calls[id]=(calls[id]||0)+1;};},set(t,k,v){t[k]=v;return true}});
 elements[id]={value:defaults[id]||'',textContent:'',width:0,height:0,style:{},addEventListener(n,f){h[n]=f},trigger(n){assert(h[n],id+':'+n);h[n]()},getContext(){return ctx},getBoundingClientRect(){return {width:id==='phase'?108:320,height:id==='phase'?108:300}},setAttribute(){},removeAttribute(){}};
}
const root={querySelector(s){return elements[s.slice(4)]},appendChild(e){}};
const dom={getElementById(id){assert.equal(id,'pdc-phase-lab');return root},createElement(){return {style:{},setAttribute(){},remove(){}}},documentElement:{}};
const sandbox={document:dom,window:{devicePixelRatio:1},getComputedStyle(){return {color:'#334455'}},console,Math};
vm.createContext(sandbox);
for(const name of ['inherited-pdc-core.js','lift.js','visual-ui.js'])vm.runInContext(fs.readFileSync(name,'utf8'),sandbox);
const e=elements;
assert(e.state.textContent.startsWith('Value: -5'));
assert(e.base.textContent.includes('Original coordinate'));
const original=e.base.textContent;
e.zeroi.trigger('click');assert(e.base.textContent===original);
e.swap.trigger('click');assert.equal(e.q.value,'-1/5');e.swap.trigger('click');assert.equal(e.q.value,'-5');
e.neg.trigger('click');assert.equal(e.q.value,'5');
e.q.value='43/66';e.q.trigger('change');assert(e.state.textContent.includes('43/66'));
for(const stage of ['full','long','flat']){e.stage.value=stage;e.stage.trigger('change');assert(e.base.textContent.includes('Original coordinate'))}
e.source.value='ratios';e.source.trigger('change');
e.layout.value='gates';e.layout.trigger('change');
e.method.value='anchor';e.method.trigger('change');
e.q.value='0/-1';e.q.trigger('change');assert(e.state.textContent.includes('Value: 0'));assert(e.angleval.textContent.includes('180'));
e.swap.trigger('click');assert(e.state.textContent.includes('Formal pole'));e.swap.trigger('click');assert(e.state.textContent.includes('Value: 0'));
e.q.value='0/0';e.q.trigger('change');assert(e.state.textContent.startsWith('Enter'));
e.q.value='-1';e.q.trigger('change');e.plus.trigger('click');assert.equal(e.angleval.textContent,'90.0°');
for(const mode of ['twin','closed','full','real']){e.mode.value=mode;e.mode.trigger('change')}
assert(calls.torus>0&&calls.pdc>0&&calls.phase>0);
const standalone=fs.readFileSync('PDC-complex-orientation-lab.html','utf8');
const fragment=standalone.slice(standalone.indexOf('<div id="pdc-phase-lab">'));
for(const id of ids)assert(fragment.includes('id="ph-'+id+'"'));
assert(fragment.startsWith('<div')&&!fragment.includes('<!doctype'));
console.log(JSON.stringify({mocked_ui_controls:ids.length,torus_draw_calls:calls.torus,pdc_draw_calls:calls.pdc,phase_draw_calls:calls.phase,errors:0}));
