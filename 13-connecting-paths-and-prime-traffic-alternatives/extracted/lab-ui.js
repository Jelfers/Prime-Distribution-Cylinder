(()=>{
 const P=PDCPaths,$=i=>document.getElementById(i),B='#61b9ff',R='#f5a3b7',G='#8ee5bf',mut='#b4c4d6',grid='#36495d',txt='#eaf1fa';
 const controls=['model','map','beta','op','a','b','branch','turn','wind','t','az','el'];let cache=null;
 function C(id){const el=$(id),rect=el.getBoundingClientRect(),ratio=Math.min(2,window.devicePixelRatio||1);el.width=rect.width*ratio;el.height=rect.height*ratio;const c=el.getContext('2d');c.setTransform(ratio,0,0,ratio,0,0);c.clearRect(0,0,rect.width,rect.height);return [c,rect.width,rect.height]}
 function label(c,s,x,y,clr=mut,align='center'){c.fillStyle=clr;c.font='11px system-ui';c.textAlign=align;c.fillText(s,x,y)}
 function line(c,pts,clr,width=1){if(!pts.length)return;c.beginPath();c.moveTo(...pts[0]);for(const p of pts.slice(1))c.lineTo(...p);c.strokeStyle=clr;c.lineWidth=width;c.stroke()}
 function dot(c,p,clr,rad=4){c.beginPath();c.arc(...p,rad,0,Math.PI*2);c.fillStyle=clr;c.fill()}
 function trace(c,points,selected,project,ts,loop){const halves=loop?[points.filter((_,i)=>ts[i]<=.5),points.filter((_,i)=>ts[i]>=.5)]:[points];halves.forEach((a,i)=>line(c,a.map(project).filter(Boolean),i?R:B,2.4));for(const p of [points[0],points.at(-1)]){const z=project(p);if(z)dot(c,z,txt,3)}const pos=project(selected);if(pos)dot(c,pos,G,5);}
 function plotLanes(model){
  const [c,W,H]=C('lanes'),names=['original','alternative_1','alternative_2'],D=31,L=15,dx=(W-2*L)/(D-1);
  names.forEach((key,i)=>{const y=24+i*(H-24)/3;label(c,['Original','Alternative 1','Alternative 2'][i],L,y-12,key===model?G:mut,'left');line(c,[[L,y+5],[W-L,y+5]],grid);
   for(let n=1;n<=D;n++){const x=L+(n-1)*dx,z=y+5-P.maps[key][n]*12;dot(c,[x,z],P.prime[n]?B:mut,2.8);if(W>650||n%2===1)label(c,String(n),x,y+28,mut)}
  });
 }
 function camera(v){const az=Number($('az').value)*Math.PI/180,el=Number($('el').value)*Math.PI/180,x=Math.cos(az)*v[0]-Math.sin(az)*v[1],y=Math.sin(az)*v[0]+Math.cos(az)*v[1];return [x,Math.cos(el)*v[2]-Math.sin(el)*y]}
 function plotCylinder(model){
  const [c,W,H]=C('cylinder'),N=31,sc=Math.min(W*.26,H*.34),hh=H*.68;
  const az=Number($('az').value)*Math.PI/180,el=Number($('el').value)*Math.PI/180;
  const proj=(x,y,z)=>{const X=Math.cos(az)*x-Math.sin(az)*y,Y=Math.sin(az)*x+Math.cos(az)*y;return [W/2+sc*X,H/2-sc*Math.sin(el)*Y-hh*(z-(N+1)/2)/(N-1)*Math.cos(el)]};
  for(let n of [1,8,16,24,31])line(c,Array.from({length:91},(_,i)=>proj(Math.cos(i*Math.PI/45),Math.sin(i*Math.PI/45),n)),grid,.75);
  for(let k=0;k<8;k++){const t=k*Math.PI/4;line(c,[proj(Math.cos(t),Math.sin(t),1),proj(Math.cos(t),Math.sin(t),N)],grid,.7)}
  const d=[];
  for(let n=1;n<=N;n++)for(const sign of [1,-1]){const t=Math.PI*P.maps[model][n]/2,x=sign*Math.sin(t),y=sign*Math.cos(t);d.push({at:proj(x,y,n),z:Math.sin(az)*x+Math.cos(az)*y,n,sign})}
  d.sort((a,b)=>a.z-b.z);for(const p of d){dot(c,p.at,p.sign>0?B:R,P.prime[p.n]?4:2.8);if(p.n<=5||p.n%5===0)label(c,String(p.sign*p.n),p.at[0]+8,p.at[1]-3,mut,'left')}
 }
 function fmt(n){return Math.abs(n)<1e-9?'0':Number(n.toPrecision(6)).toString()}
 function qfmt(q){if(!q)return 'formal pole';if(!q[1]||Math.abs(q[1])<1e-9)return fmt(q[0]);if(Math.abs(q[0])<1e-9)return fmt(q[1])+'i';return fmt(q[0])+(q[1]<0?' − ':' + ')+fmt(Math.abs(q[1]))+'i'}
 function render(){
  const settings={model:$('model').value,map:$('map').value,beta:Number($('beta').value),op:$('op').value,branch:Number($('branch').value),turn:$('turn').value,wind:Number($('wind').value)};
  try{
   const A=P.parse($('a').value),B0=P.parse($('b').value),key=JSON.stringify([A,B0,settings]);if(!cache||key!==cache.key)cache={key,data:P.make(A,B0,settings)};
   const D=cache.data,pts=D.points,ts=D.ts,sel=D.evalStep(Number($('t').value)),end=pts.at(-1),start=pts[0],loop=settings.op.includes('loop');
   $('tval').textContent=Math.round(Number($('t').value)*100)+'%';$('status').className='status';
   const angle=x=>fmt(((x*180/Math.PI)%360+360)%360)+'°';
   $('status').textContent='Start: '+qfmt(start.q)+'  →  Result: '+qfmt(end.q)+'\nAt selected point: '+qfmt(sel.q)+' · denominator orientation '+angle(sel.f)+'\nOperand lane: '+fmt(D.delta)+' · numerical factor angle '+fmt(D.theta*180/Math.PI)+'°'+(loop?' · full-state endpoint gap '+fmt(P.gap(start,end)):'')+(D.zeroT!==null?'\nZero crossing: '+fmt(D.zeroT*100)+'% at orientation '+angle(D.evalStep(D.zeroT).f):'')+'\nEndpoint pair: ('+qfmt(end.a)+', '+qfmt(end.b)+')';
   plotLanes(settings.model);plotCylinder(settings.model);
   {
    const [c,W,H]=C('quotient'),qpts=pts.filter(p=>p.q&&!p.pole),m=Math.max(1,...qpts.map(p=>P.mag(p.q))),s=Math.min(W,H)*.41/m;
    const pmap=p=>p.q?[W/2+s*p.q[0],H/2-s*p.q[1]]:null;
    line(c,[[12,H/2],[W-12,H/2]],grid);line(c,[[W/2,12],[W/2,H-12]],grid);label(c,'Re',W-15,H/2-8);label(c,'Im',W/2+12,16);dot(c,[W/2,H/2],mut,2);
    trace(c,pts,sel,pmap,ts,loop);
    if(D.zeroT!==null)dot(c,[W/2,H/2],G,5);
    if(end.pole)label(c,'→ formal pole (finite samples only)',W/2,H-10);
   }
   {
    const [c,W,H]=C('phase'),rad=Math.min(W,H)*.37,project=p=>[W/2+rad*Math.cos(p.f),H/2-rad*Math.sin(p.f)];
    line(c,Array.from({length:181},(_,i)=>project({f:i*Math.PI/90})),grid);for(let i=0;i<4;i++){const p=project({f:i*Math.PI/2});label(c,['0°','90°','180°','270°'][i],W/2+(rad+15)*Math.cos(i*Math.PI/2),H/2-(rad+15)*Math.sin(i*Math.PI/2))}
    trace(c,pts,sel,project,ts,loop);label(c,angle(sel.f),W/2,H/2+4,G);
   }
   {
    const [c,W,H]=C('sphere'),s=Math.min(W,H)*.39,proj=v=>{const q=camera(v);return [W/2+s*q[0],H/2-s*q[1]]},pmap=p=>proj([...p.chi,p.z]);
    const seq=fn=>Array.from({length:121},(_,i)=>proj(fn(i*Math.PI/60)));
    for(let z of [-.75,-.5,0,.5,.75])line(c,seq(t=>[Math.sqrt(1-z*z)*Math.cos(t),Math.sqrt(1-z*z)*Math.sin(t),z]),grid,.7);
    for(let i=0;i<8;i++)line(c,seq(t=>[Math.sin(t)*Math.cos(i*Math.PI/4),Math.sin(t)*Math.sin(i*Math.PI/4),Math.cos(t)]),grid,.7);
    const a=proj([0,0,-1]),b=proj([0,0,1]);dot(c,a,mut,3);dot(c,b,mut,3);label(c,'Zero',a[0],a[1]+14);label(c,'Pole',b[0],b[1]-9);
    trace(c,pts,sel,pmap,ts,loop);
   }
   {
    const [c,W,H]=C('lift');let best={min:-1,i:0,sign:1};
    for(let i=0;i<4;i++)for(const sign of [-1,1]){const min=Math.min(...pts.map(p=>1-sign*p.vector[i]));if(min>best.min)best={min,i,sign}}
    // Choose among eight projection poles, staying well away from sampled path.
    function v3(p){const d=1-best.sign*p.vector[best.i];return p.vector.filter((_,i)=>i!==best.i).map(x=>x/d)}
    const all=pts.map(p=>camera(v3(p)));const xc=all.reduce((s,p)=>s+p[0],0)/all.length,yc=all.reduce((s,p)=>s+p[1],0)/all.length;
    const max=Math.max(.25,...all.map(p=>Math.hypot(p[0]-xc,p[1]-yc))),s=Math.min(W,H)*.43/max;
    const pmap=p=>{const v=camera(v3(p));return [W/2+s*(v[0]-xc),H/2-s*(v[1]-yc)]};
    trace(c,pts,sel,pmap,ts,loop);label(c,'Green: selected full state',W/2,H-5,G);
   }
  }catch(e){$('status').className='status error';$('status').textContent=e.message;for(const id of ['quotient','phase','sphere','lift'])C(id)}
 }
 for(const id of controls)$(id).addEventListener(id==='t'||id==='az'||id==='el'||id==='a'||id==='b'?'input':'change',render);
 if(typeof ResizeObserver!=='undefined')new ResizeObserver(render).observe(document.querySelector('main'));render();
})();
