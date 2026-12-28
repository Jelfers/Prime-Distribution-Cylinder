(()=>{
 const root=document.getElementById('pdc-infinity-view'),$=id=>root.querySelector('#il-'+id),ids=['offset','view','elev','map','mode','offsetval','status','canvas','note'];
 const E=Object.fromEntries(ids.map(x=>[x,$(x)])),PI=Math.PI,N=1000;
 const lanes=PDC.lanes;
 function lane(r){
  if(r===0||!Number.isFinite(r))return 0;
  const m=Math.max(r,1/r);if(m>N)return 0;
  const n=Math.floor(m);return lanes[n]+(m-n)*(lanes[n+1]-lanes[n]);
 }
 const colors=()=>{const e=document.createElement('span');e.style.display='none';root.appendChild(e);const get=k=>{e.style.color='var('+k+')';return getComputedStyle(e).color};const C=[get('--viz-series-1'),get('--viz-series-2'),get('--foreground'),get('--border')];e.remove();return C};
 function draw(){
  const delta=Number(E.offset.value)*PI/180,az=Number(E.view.value)*PI/180,el=Number(E.elev.value)*PI/180,map=E.map.value,mode=E.mode.value;
  E.offsetval.textContent=E.offset.value+'°';E.status.textContent=delta===0?'One shared zero → figure-eight connectivity':Number(E.offset.value)===180?'One shared pole → figure-eight connectivity':'Disjoint loops · linking number |1|';
  E.note.textContent=mode==='none'?'Stereographic projection of the normalized pair torus.':'Sampled prime modulation through magnitude 1,000 and reciprocal 1/1,000; unresolved endpoint oscillations are not drawn.';
  const bounds=E.canvas.getBoundingClientRect(),W=bounds.width,H=bounds.height,ratio=Math.min(window.devicePixelRatio||1,2),ctx=E.canvas.getContext('2d');
  E.canvas.width=Math.round(W*ratio);E.canvas.height=Math.round(H*ratio);ctx.setTransform(ratio,0,0,ratio,0,0);ctx.clearRect(0,0,W,H);
  const [Cneg,Cpos,fg,grid]=colors(),scale=Math.min(W,H)*.175;
  const camera=p=>{const x=Math.cos(az)*p[0]-Math.sin(az)*p[1],y=Math.sin(az)*p[0]+Math.cos(az)*p[1];return [W/2+scale*x,H/2-scale*(Math.cos(el)*p[2]-Math.sin(el)*y),Math.cos(el)*y+Math.sin(el)*p[2]]};
  const P=(t,p)=>PhaseLift.projection(t,p);
  const segments=[];
  function path(pts,col,width,alpha){
   const q=pts.map(camera);for(let i=1;i<q.length;i++)segments.push({a:q[i-1],b:q[i],z:(q[i-1][2]+q[i][2])/2,col,width,alpha});
  }
  const seq=(f,n=200)=>Array.from({length:n+1},(_,i)=>f(i/n));
  const uv=(a,b)=>{const d=Math.SQRT2-Math.sin(b);return [Math.cos(a)/d,Math.sin(a)/d,Math.cos(b)/d]};
  for(let i=0;i<12;i++){const a=2*PI*i/12;path(seq(t=>uv(a,t*2*PI),90),grid,0.6,.45);path(seq(t=>uv(t*2*PI,a),90),grid,.6,.45)}
  let ts=seq(u=>u*PI/2,1000);
  if(mode!=='none'){
   // The displayed truncated strands follow every integer lane through N and its reciprocal.
   // Include boundary endpoints separately; do not fabricate high-frequency interpolation past N.
   ts=[];
   for(let n=1;n<=N;n++)for(let k=0;k<5;k++){
    const r=n+k/5;if(r>N)continue;
    ts.push(Math.atan(r));ts.push(Math.atan(1/r));
   }
   ts.sort((a,b)=>a-b);
  }
  const ends=[];
  for(const [sign,off,col] of [[-1,0,Cneg],[1,delta,Cpos]]){
   for(const epsilon of [-1,1]){
    const pts=ts.map(t=>{
      const r=Math.tan(t),th=map==='angular'?PI-2*t:PI*Math.cos(t)/(Math.sin(t)+Math.cos(t)),w=Math.sin(2*t);
      const L=mode==='none'?0:PI/2*lane(r)*(mode==='damped'?w:w*w);
      return P(sign*t,epsilon*th+off+L);
    });
    path(pts,col,2.7,1);
   }
   ends.push([P(0,PI+off),col],[P(sign*PI/2,off),col]);
  }
  segments.sort((a,b)=>a.z-b.z);for(const s of segments){ctx.beginPath();ctx.moveTo(s.a[0],s.a[1]);ctx.lineTo(s.b[0],s.b[1]);ctx.strokeStyle=s.col;ctx.lineWidth=s.width;ctx.globalAlpha=s.alpha;ctx.stroke();}
  ctx.globalAlpha=1;for(const [p,col] of ends){const x=camera(p);ctx.beginPath();ctx.arc(x[0],x[1],4.4,0,2*PI);ctx.fillStyle=fg;ctx.fill()}
 }
 for(const id of ['offset','view','elev','map','mode'])E[id].addEventListener(id==='map'||id==='mode'?'change':'input',draw);
 if(typeof ResizeObserver!=='undefined')new ResizeObserver(draw).observe(root);
 draw();
})();
