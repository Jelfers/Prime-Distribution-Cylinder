(()=>{
 const root=document.getElementById('pdc-phase-lab'),get=s=>root.querySelector('#ph-'+s);
 const $=Object.fromEntries(['q','mode','height','spin','plus','minus','swap','neg','zeroi','phase','angle','angleval','state','torus','stage','layout','opt','source','method','pdc','base'].map(x=>[x,get(x)]));
 const TAU=2*Math.PI,wrap=x=>Math.atan2(Math.sin(x),Math.cos(x));
 let q=-5,frac=PDC.rat(5),phi=PhaseLift.angle(5);
 const css=()=>{const temp=document.createElement('span');temp.setAttribute('aria-hidden','true');temp.style.display='none';root.appendChild(temp);const col=k=>{temp.style.color='var('+k+')';return getComputedStyle(temp).color};const colors={fg:col('--foreground'),muted:col('--muted-foreground'),border:col('--border'),s:[1,2,3,4].map(n=>col('--viz-series-'+n))};temp.remove();return colors};
 function parse(){
  const s=$.q.value.trim().toLowerCase();
  if(s==='pole'||s==='1/0'||s==='-1/0'){q=Infinity;frac=null;if(s==='-1/0')phi=Math.PI;else if(s==='1/0')phi=0;return true}
  const m=s.match(/^([+-]?\d+)(?:\s*\/\s*([+-]?\d+))?$/);
  if(!m)return false;
  const a=Number(m[1]),b=m[2]?Number(m[2]):1;
  if(!Number.isSafeInteger(a)||!Number.isSafeInteger(b)||b===0||Math.abs(a)>99999||Math.abs(b)>99999)return false;
  q=a/b;frac=PDC.rat(Math.abs(a),Math.abs(b));if(a===0&&m[2])phi=b<0?Math.PI:0;return true
 }
 function qtext(){return !Number.isFinite(q)?'pole':(q<0?'-':'')+frac.key}
 function setup(canvas){
  const box=canvas.getBoundingClientRect(),w=Math.max(10,box.width),h=Math.max(10,box.height),d=Math.min(window.devicePixelRatio||1,2);
  if(canvas.width!==Math.round(w*d)||canvas.height!==Math.round(h*d)){canvas.width=Math.round(w*d);canvas.height=Math.round(h*d);}
  const c=canvas.getContext('2d');c.setTransform(d,0,0,d,0,0);c.clearRect(0,0,w,h);return{c,w,h}
 }
 function camera(w,h,scale,az,elev,center=[0,0,0]){
  const ca=Math.cos(az),sa=Math.sin(az),ce=Math.cos(elev),se=Math.sin(elev);
  return p=>{const x=p[0]-center[0],y=p[1]-center[1],z=p[2]-center[2],X=ca*x-sa*y,Y=sa*x+ca*y;return [w/2+scale*X,h/2-scale*(ce*z-se*Y),ce*Y+se*z]}
 }
 function line(c,points,color,width,opacity=1){
  c.beginPath();points.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));c.strokeStyle=color;c.globalAlpha=opacity;c.lineWidth=width;c.stroke();c.globalAlpha=1
 }
 function disk(c,p,r,color,alpha=1){c.beginPath();c.arc(p[0],p[1],r,0,TAU);c.fillStyle=color;c.globalAlpha=alpha;c.fill();c.globalAlpha=1}
 function outline(c,p,r,color,width=2){c.beginPath();c.arc(p[0],p[1],r,0,TAU);c.strokeStyle=color;c.lineWidth=width;c.stroke()}
 function sequence(f,n=180){return Array.from({length:n+1},(_,i)=>f(i/n))}
 function torusDraw(C){
  const {c,w,h}=setup($.torus),az=Number($.spin.value)*Math.PI/180,cam=camera(w,h,Math.min(w,h)*.185,az,.50);
  const uv=(a,b)=>{const den=Math.SQRT2-Math.sin(b);return [Math.cos(a)/den,Math.sin(a)/den,Math.cos(b)/den]};
  const segments=[];
  function path(points,color,width,alpha){
   const p=points.map(cam);for(let k=1;k<p.length;k++)segments.push({p:[p[k-1],p[k]],z:(p[k-1][2]+p[k][2])/2,color,width,alpha});
  }
  for(let i=0;i<16;i++){const a=TAU*i/16;path(sequence(t=>uv(a,t*TAU),120),C.border,.7,.55);path(sequence(t=>uv(t*TAU,a),120),C.border,.7,.55)}
  const drawBridge=(sign,branch,anti)=>path(sequence(t=>PhaseLift.project(PhaseLift.bridge(t*Math.PI/2,sign,branch,anti,$.height.value)),220),C.s[sign===-1?0:1],anti?1.4:2.2,anti?.8:1);
  if($.mode.value==='twin'){drawBridge(-1,1,false);drawBridge(-1,-1,false)}
  if($.mode.value==='closed'||$.mode.value==='full')for(const sign of [-1,1])for(const branch of [-1,1])for(const anti of [false,true])drawBridge(sign,branch,anti);
  if($.mode.value==='real'||$.mode.value==='full')for(const sign of [-1,1])for(const p of [0,Math.PI])path(sequence(t=>PhaseLift.projection(sign*t*Math.PI/2,p)),C.s[sign===-1?0:1],1.5,.6);
  path(sequence(t=>PhaseLift.projection(0,t*TAU)),C.s[2],2.8,1);
  path(sequence(t=>PhaseLift.projection(Math.PI/2,t*TAU)),C.s[3],2.8,1);
  for(const s of segments.sort((a,b)=>a.z-b.z))line(c,s.p,s.color,s.width,s.alpha);
  const point=cam(PhaseLift.projection(Number.isFinite(q)?Math.atan(q):Math.PI/2,phi));
  disk(c,point,5,C.fg);outline(c,point,8,C.fg,1.6)
 }
 function phaseDraw(C){
  const {c,w,h}=setup($.phase),p=[w/2,h/2],r=Math.min(w,h)*.35;
  outline(c,p,r,C.border,1.2);
  for(let j=0;j<4;j++){
   const a=j*Math.PI/2,x=p[0]+r*Math.cos(a),y=p[1]-r*Math.sin(a);disk(c,[x,y],2.6,C.muted);
   c.font='12px system-ui';c.fillStyle=C.fg;c.textAlign='center';c.textBaseline='middle';c.fillText(['1','i','−1','−i'][j],p[0]+(r+12)*Math.cos(a),p[1]-(r+12)*Math.sin(a))
  }
  const a=[p[0]+r*Math.cos(phi),p[1]-r*Math.sin(phi)];line(c,[p,a],C.s[3],2);disk(c,a,4,C.s[3])
 }
 function pdcDraw(C){
  const {c,w,h}=setup($.pdc),stage=$.stage.value,method=$.method.value,layout=$.layout.value,M=23;
  const m=PDC.makeModel(Number($.opt.value),$.source.value,32,layout);
  const end=Math.max(23,Number.isFinite(q)?Math.min(99999,Math.ceil(Math.abs(q))):23),az=stage==='flat'?0:Number($.spin.value)*Math.PI/180;
  const norm=p=>stage==='long'?[p[0]*.75,p[1],p[2]]:stage==='flat'?[p[0]*.85,p[1],(p[2]/end-.5)*3]:[p[0],p[1],(p[2]/end-.5)*3];
  const cam=camera(w,h,Math.min(w,h)*(stage==='long'?.24:.25),az,stage==='flat'?0:.39);
  const to=p=>cam(norm(p)),g=C.border;
  if(stage==='full'){
   for(let i=0;i<=8;i++){const z=end*i/8;line(c,sequence(t=>to([Math.cos(t*TAU),Math.sin(t*TAU),z]),90),g,.65,.65)}
   for(let i=0;i<8;i++){const a=i*TAU/8;line(c,[to([Math.cos(a),Math.sin(a),0]),to([Math.cos(a),Math.sin(a),end])],g,.7,.65)}
  }else if(stage==='long'){
   for(const sign of [-1,1])for(const x of [-1,0,1])line(c,sequence(t=>to([sign*(-PDC.A+PDC.d*x),Math.cos(TAU*t),Math.sin(TAU*t)])),g,.8,.7)
  }else {
   for(const x of [-1,0,1])line(c,[to([x,0,0]),to([x,0,end])],g,.8,.7)
  }
  const pts=[];
  // Original coordinates, not compactified; only the finite displayed sample is thinned.
  for(const p of PDC.sample(m,8,Math.min(23,end)).filter(x=>x.b===1||x.anchor)){
   for(const s of [-1,1]){
    const xy=to(PDC.coord(p,m,stage,method,s,M));
    pts.push({xy,s,p});
   }
  }
  for(const {xy,s,p} of pts.sort((a,b)=>a.xy[2]-b.xy[2])){
   disk(c,xy,p.kind==='prime'?3.2:p.b===1?2.4:1.7,C.s[s<0?0:1],p.b===1?.9:.65);
  }
  if(Number.isFinite(q)&&q!==0&&frac&&frac.q<99999){
   const p={...frac,x:PDC.lane(frac,m.anchors,layout)},base=PDC.coord(p,m,stage,method,q<0?-1:1,M),xy=to(base);
   disk(c,xy,5,C.fg);outline(c,xy,8,C.fg);
   $.base.textContent='Original coordinate: ('+base.map(x=>(Math.abs(x)<1e-10?0:x).toFixed(3)).join(', ')+')';
  }else $.base.textContent='No original PDC assignment for this boundary expression.';
 }
 function render(){
  const C=css();phi=wrap(phi);$.angle.value=String(Math.round(phi*180/Math.PI));$.angleval.textContent=(phi*180/Math.PI).toFixed(1)+'°';
  const k=Math.abs(Math.abs(phi)-Math.PI)<1e-8?'pole':Math.tan(phi/2).toPrecision(5);
  $.state.textContent=(Number.isFinite(q)?'Value: '+qtext():'Formal pole direction; no quotient')+' · Phase coordinate: '+k;
  torusDraw(C);phaseDraw(C);pdcDraw(C)
 }
 function synchronize(){ $.q.value=qtext();render() }
 $.q.addEventListener('change',()=>{if(parse()){ $.q.removeAttribute('aria-invalid');render()}else{$.q.setAttribute('aria-invalid','true');$.state.textContent='Enter a signed integer, fraction, zero, or pole.'}});
 $.angle.addEventListener('input',()=>{phi=Number($.angle.value)*Math.PI/180;render()});
 for(const x of ['mode','height','spin','stage','layout','opt','source','method'])$[x].addEventListener(x==='spin'?'input':'change',render);
 $.plus.addEventListener('click',()=>{if(Number.isFinite(q)){phi=PhaseLift.angle(Math.abs(q),$.height.value)}else phi=0;render()});
 $.minus.addEventListener('click',()=>{if(Number.isFinite(q)){phi=-PhaseLift.angle(Math.abs(q),$.height.value)}else phi=0;render()});
 $.swap.addEventListener('click',()=>{
  if(!Number.isFinite(q)){q=0;frac=PDC.rat(0)}else if(q===0){q=Infinity;frac=null}else{if(q<0)phi+=Math.PI;const sign=q<0?-1:1;frac=PDC.rat(frac.b,frac.a);q=sign*frac.q}
  synchronize()
 });
 $.neg.addEventListener('click',()=>{if(!Number.isFinite(q))phi+=Math.PI;else q=-q;synchronize()});
 $.zeroi.addEventListener('click',()=>{if(Number.isFinite(q)){phi+=Math.PI/2;render()}});
 if(typeof ResizeObserver!=='undefined')new ResizeObserver(render).observe(root);
 if(typeof MutationObserver!=='undefined')new MutationObserver(render).observe(document.documentElement,{attributes:true,attributeFilter:['class','style','data-theme']});
 render();
})();
