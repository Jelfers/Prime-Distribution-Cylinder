const fs=require('fs'),vm=require('vm'),assert=require('assert');
const html=fs.readFileSync('PDC-zero-orientation-lab.html','utf8'),src=html.match(/<script>([\s\S]*?)<\/script>/)[1];
class E{constructor(){this.value='';this.dataset={};this.events={};this.attrs={};this.children=[];this.textContent='';}getBoundingClientRect(){return {width:450}}setAttribute(k,v){this.attrs[k]=v}append(...v){this.children.push(...v)}replaceChildren(...v){this.children=v}addEventListener(k,f){this.events[k]=f}fire(k){this.events[k]({preventDefault(){}})}querySelectorAll(){return this.children}}
const els={};for(const m of html.matchAll(/id="pdc-z-([^"]+)"/g))els[m[1]]=new E();
const el=k=>els[k];const root=new E();root.querySelector=id=>{const e=els[id.replace('#pdc-z-','')];assert(e,id);return e};
for(const [k,v] of Object.entries({a:'0',b:'1',mode:'L2',prime:'23',ca:'43',cb:'66'}))el(k).value=v;
for(const [group,key,values] of [['presets','pair',['0,1','1,0','0,-1','-1,0','0,0']],['transforms','op',['reciprocal','num','den','quarter','half']],['cancel-mode','cancel',['num','den']]])for(const value of values){const b=new E();b.dataset[key]=value;el(group).children.push(b);}
const env={document:{getElementById:()=>root,createElementNS:()=>new E()},ResizeObserver:class{observe(){}},console};
vm.runInNewContext(src,env);
assert.match(el('detail').textContent,/0\/1.*ordinary value 0/);
el('transforms').children[0].fire('click');assert.match(el('detail').textContent,/1\/0.*undefined/);
el('transforms').children[3].fire('click');assert.match(el('detail').textContent,/0\/−1/);
el('transforms').children[0].fire('click');assert.match(el('detail').textContent,/−1\/0.*undefined/);
el('presets').children[4].fire('click');assert.match(el('detail').textContent,/no quotient or direction/);
for(const mode of ['raw','L1','Linf','projective','pdc-rational','pdc-arctan','L2']){el('mode').value=mode;el('mode').fire('change');assert(el('plot').children.length===1);}
assert.match(el('cancel-result').textContent,/0\/4356.*0\/1/);
el('cancel-mode').children[1].fire('click');assert.match(el('cancel-result').textContent,/0\/−4356.*0\/−1/);
el('show-cancel').fire('click');assert.match(el('detail').textContent,/0\/−1/);
el('cb').value='0';el('cb').fire('change');assert(el('show-cancel').disabled);
el('prime').value='9999991';el('prime').fire('change');assert.match(el('prime-detail').textContent,/0\.00000573/);
console.log('UI logic passed: presets, transformations, seven representations, prime overlay, both cancellation routes, invalid finite input.');
