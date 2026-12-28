const fs=require('fs'),vm=require('vm'),assert=require('assert');
const html=fs.readFileSync('PDC-independent-layer-overlay.html','utf8'),values={limit:'23',sign:'both',region:'both',steps:'2',lower:'reciprocal',az:'32',el:'18',a:'7',b:'4',op:'multiply',map:'rational',beta:'1',branch:'1',t:'1'};
const ctx=new Proxy({}, {get:(a,k)=>a[k]??(()=>{}),set:(a,k,v)=>(a[k]=v,true)}),els={};
const ids=[...html.matchAll(/id="([^"]+)"/g)].map(m=>m[1]);
for(let id of ids)els[id]={value:values[id]??'',checked:!['alternative_2'].includes(id),textContent:'',innerHTML:'',clientWidth:520,clientHeight:['phase'].includes(id)?270:560,getContext:()=>ctx,getBoundingClientRect:()=>({left:0,top:0}),addEventListener:(k,f)=>els[id][k]=f};
const document={getElementById:id=>{assert(els[id],id);return els[id]},querySelectorAll:()=>ids.filter(k=>els[k].input!==undefined||values[k]!==undefined||['original','alternative_1','alternative_2','primes','composites','fractions','contacts','traces','labels'].includes(k)).map(k=>els[k])};
const sandbox={document,window:{devicePixelRatio:1,addEventListener:()=>{}},console,Math,Array,Set,Map,Number,Infinity};vm.createContext(sandbox);
vm.runInContext(html.match(/<script>([\s\S]*)<\/script>/)[1],sandbox);
assert(els.stats.textContent.includes('Original ↔ Alternative 1: 15 same-lane sampled magnitudes'),els.stats.textContent);
assert(els.arithmetic.innerHTML.includes('Original'));
assert(els.arithmetic.innerHTML.includes('28'));
els.alternative_2.checked=true;els.alternative_2.input();assert(els.stats.textContent.includes('Alternative 2'));
for(let reg of ['upper','lower','both'])for(let sign of ['positive','negative','both'])for(let steps of ['1','2','4','8']){els.region.value=reg;els.sign.value=sign;els.steps.value=steps;els.steps.input();assert(els.stats.textContent.includes('sampled'))}
els.lower.value='center';els.lower.input();assert(els.stats.textContent.includes('sampled'));
for(let op of ['multiply','true_divide','raw_divide','add','subtract','true_loop','loop']){els.op.value=op;els.op.input();assert(els.arithmetic.innerHTML.includes('Alternative 2'))}
els.a.value='2/3';els.b.value='3i';els.a.input();assert(els.arithmetic.innerHTML.includes('i'));
els.b.value='0';els.op.value='raw_divide';els.op.input();assert(els.arithmetic.innerHTML.includes('formal pole'));
els.flat.click({clientX:250,clientY:170});els.cylinder.click({clientX:250,clientY:180});assert(els.flatInspect.textContent);
console.log('PASS: 36 region/sign/sample combinations; all layers, 7 operations, fractions/imaginary input, formal boundaries, click inspection. Mock DOM/canvas only; no visual browser inspection.');
