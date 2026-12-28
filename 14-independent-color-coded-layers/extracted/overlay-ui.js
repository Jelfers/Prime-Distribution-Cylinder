(()=>{
const P=PDCPaths,$=id=>document.getElementById(id),PI=Math.PI;
const models=['original','alternative_1','alternative_2'], names=['Original','Alternative 1','Alternative 2'];
const categories=['Prime','Composite left','Composite center','Composite right','Fraction','Negative sign','Unit','Zero / pole'];
const colors=[
['#bcecff','#327acb','#589fdf','#42c7f4','#8bc7f2','#4879b0','#e0f6ff','#d3f5ff'],
['#ffe4a7','#bc671c','#df9c40','#ffbd51','#edc38a','#ae7740','#fff3d9','#ffe7c5'],
['#e5d3ff','#9161c8','#b389e1','#cd9bff','#c1ade6','#8565ab','#f6eaff','#e8d6ff']];
const active=()=>models.map((m,i)=>$(m).checked?i:-1).filter(i=>i>=0);
const fmt=x=>Number(x.toPrecision(6)).toString();
function category(q,lane){let r=Math.abs(q);if(q<0)return 5;if(r===1)return 6;if(!Number.isInteger(r))return 4;if(P.prime[r])return 0;return lane===0?2:lane<0?1:3}
function categoryName(q,l){return q<0?'negative '+categories[category(-q,l)].toLowerCase():categories[category(q,l)]}
function lane(q,m){return Math.abs(q)<1&&$('lower').value==='center'?0:P.lane(Math.abs(q),models[m])}
function ht(r){return r<1?2-1/r:r}
function viewHeight(r){return $('region').value==='lower'?1/r:ht(r)}
function canvas(id){let el=$(id),w=el.clientWidth||500,h=el.clientHeight||490,d=Math.min(window.devicePixelRatio||1,2);el.width=w*d;el.height=h*d;let c=el.getContext('2d');c.setTransform(d,0,0,d,0,0);c.clearRect(0,0,w,h);return[c,w,h]}
function line(c,pts,col,width=1,dash=[]){if(!pts.length)return;c.beginPath();c.strokeStyle=col;c.lineWidth=width;c.setLineDash(dash);for(let i=0;i<pts.length;i++)i?c.lineTo(...pts[i]):c.moveTo(...pts[i]);c.stroke();c.setLineDash([])}
function circle(c,p,r,color,fill=true,width=1){c.beginPath();c.arc(p[0],p[1],r,0,2*PI);if(fill){c.fillStyle=color;c.fill()}else{c.strokeStyle=color;c.lineWidth=width;c.stroke()}}
function label(c,x,y,t,color='#b4c5d9',align='center'){c.font='11px system-ui';c.textAlign=align;c.fillStyle=color;c.fillText(t,x,y)}
function data(){
 let N=+$('limit').value,step=+$('steps').value,reg=$('region').value,signs=$('sign').value==='both'?[1,-1]:[$('sign').value==='negative'?-1:1],samples=[];
 for(let i=step;i<=N*step;i++){let r=i/step;if(reg!=='lower')samples.push(r);if(reg!=='upper'&&(r!==1||reg==='lower'))samples.push(1/r)}
 samples.sort((a,b)=>a-b);let points=[],traces=[];
 for(let m of active())for(let s of signs){let trace=[];
 for(let r of samples){let q=s*r,l=lane(q,m),cat=category(q,l),prime=Number.isInteger(r)&&P.prime[r],composite=Number.isInteger(r)&&r>1&&!prime;
 let visible=(prime?$('primes').checked:composite?$('composites').checked:r===1||$('fractions').checked);
 let p={q,r,l,m,s,cat,visible,prime,xyz:[s*Math.sin(l*PI/2),s*Math.cos(l*PI/2),viewHeight(r)]};trace.push(p);if(visible)points.push(p)}
 traces.push({m,s,points:trace})}
 return{N,signs,reg,points,traces,samples}
}
function key(n){return Math.abs(n)<1e-10?'0':n.toFixed(10)}
function group(points,mode){let g=new Map;for(let p of points){let k=mode==='flat'?[p.q,p.s*p.l].map(key).join(';'):p.xyz.map(key).join(';');if(!g.has(k))g.set(k,[]);g.get(k).push(p)}return [...g.values()]}
const hits={flat:[],cylinder:[]};
function plot(mode,D){
 const [c,W,H]=canvas(mode),N=D.N,reg=D.reg,az=+$('az').value*PI/180,el=+$('el').value*PI/180;
 const lo=reg==='both'?2-N:1,hi=N,center=(lo+hi)/2,span=hi-lo,sc=Math.min(W*.28,H*.20),height=H*.77;
 let proj,grid='#34465c';
 if(mode==='flat'){
  let min=D.signs.length===2?-N:D.signs[0]===1?lo:-hi,max=D.signs.length===2?N:D.signs[0]===1?hi:-lo;
  // In both regions, keep signed strands on separate halves of the plane, so expanded
  // subunit display cannot be mistaken for negative numerical values.
  const fy=p=>D.signs.length===2?p.s*(viewHeight(p.r)-lo+1):p.s*viewHeight(p.r);
  if(D.signs.length===2){min=-(span+1);max=span+1}
  const x=l=>W/2+l*W*.30,y=h=>H-34-(h-min)/(max-min)*(H-70);
  proj=p=>[x(p.s*p.l),y(fy(p))];
  for(let k of [-1,0,1]){line(c,[[x(k),25],[x(k),H-23]],grid,.8,[3,5]);label(c,x(k),15,k===0?'Center':k<0?'Left':'Right')}
  if(D.signs.length===2){line(c,[[21,y(0)],[W-21,y(0)]],grid);label(c,W/2,y(0)-7,'Sign boundary (display only)')}
 }else{
  const xyz=(x,y,z)=>[W/2+sc*(Math.cos(az)*x-Math.sin(az)*y),H/2-sc*Math.sin(el)*(Math.sin(az)*x+Math.cos(az)*y)-height*(z-center)/span*Math.cos(el)];
  proj=p=>xyz(...p.xyz);
  for(let z of [lo,lo+span/4,center,lo+span*.75,hi])line(c,Array.from({length:121},(_,i)=>xyz(Math.cos(i*PI/60),Math.sin(i*PI/60),z)),grid,.8);
  for(let k=0;k<8;k++){let a=k*PI/4;line(c,[xyz(Math.sin(a),Math.cos(a),lo),xyz(Math.sin(a),Math.cos(a),hi)],grid,.6,[3,5])}
 }
 if($('traces').checked)for(let t of D.traces){let pts=t.points;
 // Densify lane interpolation in the planar and curved projection itself.
 for(let i=1;i<pts.length;i++){let a=pts[i-1],b=pts[i];const seg=[];
 // Reciprocal subunit traces should follow the same lane interpolation parameter, not linear in q.
 for(let j=0;j<=12;j++){let v=j/12,x=a.r<1&&b.r<=1?1/((1-v)/a.r+v/b.r):a.r+(b.r-a.r)*v;if(a.r<1&&b.r>1)continue;let l=lane(a.s*x,t.m);seg.push(proj({r:x,s:a.s,q:a.s*x,l,xyz:[a.s*Math.sin(l*PI/2),a.s*Math.cos(l*PI/2),viewHeight(x)]}))}
 line(c,seg,colors[t.m][t.s<0?5:4]+'70',1.2,t.s<0?[3,3]:[])}
 }
 let groups=group(D.points,mode);
 if(mode==='cylinder')groups.sort((a,b)=>{let z=g=>Math.sin(az)*g[0].xyz[0]+Math.cos(az)*g[0].xyz[1];return z(a)-z(b)});
 hits[mode]=[];
 for(let g of groups){let a=g[0],pt=proj(a);hits[mode].push({pt,group:g});let distinct=new Set(g.map(p=>p.m+';'+p.q)).size;
 let integer=Number.isInteger(a.r),rad=integer?3.7:2.2,highlight=$('contacts').checked&&distinct>1;
 g.forEach((p,i)=>{let col=colors[p.m][p.cat];circle(c,pt,rad+i*2.0,col,i===0&&p.s>0,1.65)});
 if(highlight)circle(c,pt,rad+g.length*2+1,'#f6f4df',false,.9);
 if($('labels').checked&&integer&&(N<=25||a.r<=5||a.r%5===0))label(c,pt[0]+10,pt[1]-4,g.map(p=>fmt(p.q)).filter((x,i,v)=>v.indexOf(x)===i).join('/'),'#cdd8e6','left');
 }
}
function renderBase(){let D=data();$('limitLabel').textContent=D.N;plot('flat',D);plot('cylinder',D);
 let layers=active(),pairs=[];
 for(let i=0;i<layers.length;i++)for(let j=i+1;j<layers.length;j++){let a=layers[i],b=layers[j],n=D.samples.filter(r=>Math.abs(lane(r,a)-lane(r,b))<1e-10).length;pairs.push(names[a]+' ↔ '+names[b]+': '+n+' same-lane sampled magnitudes')}
 let cross=group(D.points,'cylinder').filter(g=>new Set(g.map(x=>x.s)).size>1).length;
 $('stats').textContent=(pairs.join('\n')||'Select two layers to compare.')+'\n'+cross+' sampled opposite-signed cylinder positions (not equal numerical values).'
 $('legend').innerHTML=layers.map(i=>'<div class="legend-row"><strong>'+names[i]+'</strong>'+categories.map((k,j)=>'<span><i class="sw" style="background:linear-gradient(135deg,'+colors[i][j]+','+colors[i][j]+'85)"></i>'+k+'</span>').join('')+'</div>').join('');
 $('boundaries').innerHTML=['0/1','0/−1','1/0','−1/0'].map((b,i)=>'<div class="fiber"><strong>'+b+'</strong><div>'+layers.map(j=>'<span class="sw" style="background:'+colors[j][7]+';border:1px solid '+colors[j][j===0?0:2]+'"></span>').join('')+'<span>'+(i<2?'zero quotient • '+(i===0?'positive':'negative')+' denominator':'formal pole • '+(i===2?'positive':'negative')+' numerator')+'</span></div></div>').join('')
}
function qfmt(q){if(!q)return 'formal pole';return fmt(q[0])+(Math.abs(q[1])<1e-10?'':(q[1]>=0?'+':'')+fmt(q[1])+'i')}
function arithmetic(){const [c,W,H]=canvas('phase');let rows=[];try{
 const A=P.parse($('a').value),B=P.parse($('b').value),s={map:$('map').value,beta:+$('beta').value,branch:+$('branch').value,turn:'auto',wind:0,op:$('op').value};
 for(let m of active()){let settings={...s,model:models[m]},d=P.make(A,B,settings),end=d.evalStep(+$('t').value);rows.push({m,d,end})}
 let phases=rows.flatMap(r=>r.d.points.map(p=>p.f));if(!phases.length){$('arithmetic').textContent='Select a layer.';return}
 let lo=Math.min(...phases),hi=Math.max(...phases);if(hi-lo<.01){hi+=.5;lo-=.5}let x=t=>40+t*(W-60),y=p=>H-32-(p-lo)/(hi-lo)*(H-56);
 for(let i=0;i<=4;i++){let p=lo+(hi-lo)*i/4;line(c,[[40,y(p)],[W-20,y(p)]],'#34465c');label(c,36,y(p)+3,fmt(p/PI)+'π','#b4c5d9','right')}
 for(let r of rows){line(c,r.d.points.map((p,i)=>[x(r.d.ts[i]),y(p.f)]),colors[r.m][0],2);circle(c,[x(+$('t').value),y(r.end.f)],4,colors[r.m][0])}
 label(c,W/2,H-8,'Operation progress');$('tLabel').textContent=Math.round(+$('t').value*100)+'%';
 $('arithmetic').innerHTML='<table><thead><tr><th>Layer</th><th>Quotient at marker</th><th>Phase</th><th>Correction to canonical orientation</th></tr></thead><tbody>'+rows.map(r=>{let delta=r.end.q?P.base(r.end.q,{...s,model:models[r.m]},s.branch)-r.end.f:NaN;return '<tr><td style="color:'+colors[r.m][0]+'">'+names[r.m]+'</td><td>'+qfmt(r.end.q)+'</td><td>'+fmt(r.end.f*180/PI)+'°</td><td>'+(Number.isFinite(delta)?fmt(Math.atan2(Math.sin(delta),Math.cos(delta))*180/PI)+'°':'boundary')+'</td></tr>'}).join('')+'</tbody></table>'
 }catch(e){$('arithmetic').textContent=e.message}}
function render(){renderBase();arithmetic()}
for(let mode of ['flat','cylinder'])$(mode).addEventListener('click',e=>{let rect=$(mode).getBoundingClientRect(),x=e.clientX-rect.left,y=e.clientY-rect.top,list=hits[mode],g=list.reduce((b,a)=>Math.hypot(a.pt[0]-x,a.pt[1]-y)<(b?Math.hypot(b.pt[0]-x,b.pt[1]-y):Infinity)?a:b,null);
 $(mode==='flat'?'flatInspect':'cylInspect').textContent=g&&Math.hypot(g.pt[0]-x,g.pt[1]-y)<22?g.group.map(p=>names[p.m]+': '+fmt(p.q)+' · '+categoryName(p.q,p.l)+' · lane '+fmt(p.l)).join('\n'):'No nearby visible sample.'});
for(let el of document.querySelectorAll('input,select'))el.addEventListener('input',render);
window.addEventListener('resize',render);render();
})();
