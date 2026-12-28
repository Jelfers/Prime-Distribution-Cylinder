/* Independent arithmetic connecting paths. Positive-scale ordered-pair geometry. */
const PDCPaths=(()=>{
 const PI=Math.PI,TAU=2*PI,max=100000;
 const prime=new Uint8Array(max+2);prime.fill(1,2);
 for(let p=2;p*p<prime.length;p++)if(prime[p])for(let j=p*p;j<prime.length;j+=p)prime[j]=0;
 const maps={original:new Int8Array(max+2),alternative_1:new Int8Array(max+2),alternative_2:new Int8Array(max+2)};
 let count=0;
 for(let n=2;n<maps.original.length;n++){
  if(prime[n]){count++;maps.alternative_1[n]=n===2?-1:(count%2?1:-1);maps.alternative_2[n]=count%2?-1:1;}
  else maps.original[n]=count%2?1:-1;
 }
 const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>[-a[0],-a[1]],scale=(a,s)=>[a[0]*s,a[1]*s],mag=a=>Math.hypot(...a),arg=a=>Math.atan2(a[1],a[0]),exp=a=>[Math.cos(a),Math.sin(a)],mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]];
 function parse(s){
  s=String(s).replace(/\s/g,'').replace(/−/g,'-').toLowerCase();const imaginary=s.endsWith('i');
  if(imaginary)s=s.slice(0,-1)||'1';if(s==='-'||s==='+')s+='1';
  const parts=s.split('/');if(parts.length>2||parts.some(x=>!/^[-+]?(?:\d+(?:\.\d*)?|\.\d+)$/.test(x)))throw Error('Use a number or fraction, optionally ending in i.');
  const x=Number(parts[0])/(parts.length===2?Number(parts[1]):1);
  if(!Number.isFinite(x)||Math.abs(x)>1000||(x!==0&&Math.abs(x)<.001))throw Error('Use magnitudes from 1/1,000 to 1,000, or zero.');
  return imaginary?[0,x]:[x,0];
 }
 function lane(r,model){
  if(!r)return 0;
  const v=Math.max(r,1/r),n=Math.floor(v);if(v>max)throw Error('Magnitude outside lane sieve.');
  const a=maps[model];return a[n]+(v-n)*(a[n+1]-a[n]);
 }
 function base(q,settings,branch=1){
  const r=mag(q);if(!r)return 0;const th=settings.map==='angular'?PI-2*Math.atan(r):PI/(1+r),l=lane(r,settings.model),w=2*r/(1+r*r);
  // Positive branch, balanced clockwise counterpart at negative/imaginary axis.
  const k=q[1]<0?1:q[0]<0?2:q[1]>0?3:0;
  return branch*th+PI/2*l*w**settings.beta+k*PI/4;
 }
 function theta(p,settings){
  const r=mag(p);if(p[0]<0&&p[1]===0){
   if(settings.turn==='upper')return PI;if(settings.turn==='lower')return -PI;
   const tau=Math.sign(lane(r,settings.model))*Math.sign(r-1);return tau?-tau*PI:PI;
  }
  return arg(p);
 }
 function pair(q,f){
  const r=mag(q),n=Math.hypot(r,1),u=exp(f),a=scale(mul(q,u),1/n),b=scale(u,1/n);
  return {q,f,a,b,chi:scale(mul(a,b),2),z:mag(a)**2-mag(b)**2,vector:[...a,...b]};
 }
 function pole(q,f){
  const a=exp(arg(q)+f),b=[0,0];return {q:null,f,a,b,chi:[0,0],z:1,vector:[...a,...b],pole:true};
 }
 function make(A,B,settings){
  const f=base(A,settings,settings.branch),g=base(B,settings,settings.branch)+TAU*settings.wind,r=mag(B),th=theta(B,settings);
  const op=settings.op;if(!r&&(op==='loop' ||op==='true_loop'||op==='true_divide'))throw Error('A nonzero factor is required for this operation.');
  if(!r&&op==='raw_divide'&&!mag(A))throw Error('Raw zero/zero ends at the singular pair; it has no normalized endpoint.');
  function evalStep(t){
   if(op==='add'||op==='subtract')return pair(add(A,scale(B,(op==='add'?1:-1)*t)),f+t*g);
   if(op==='multiply'&&!r)return pair(scale(A,1-t),f+t*g);
   if(op==='raw_divide'&&!r)return t===1?pole(A,f+g):pair(scale(A,1/(1-t)),f+t*g);
   const radial=(u,sgn)=>scale(mul(A,exp(sgn*u*th)),Math.exp(sgn*u*Math.log(r)));
   if(op==='multiply')return pair(radial(t,1),f+t*g);
   if(op==='raw_divide')return pair(radial(t,-1),f+t*(g+th));
   if(op==='true_divide')return pair(radial(t,-1),f-t*g);
   if(op==='loop'||op==='true_loop'){
    if(t<=.5)return pair(radial(2*t,-1),f+2*t*(op==='loop'?g+th:-g));
    const u=2*t-1;return pair(radial(1-u,-1),f+(op==='loop'?g+th:-g)+u*g);
   }
   throw Error('Unknown operation.');
  }
  const ts=Array.from({length:481},(_,i)=>i/480);
  let zeroT=null;const sign=op==='add'?1:op==='subtract'?-1:0;
  if(sign&&r){const den=r*r,z=-sign*(A[0]*B[0]+A[1]*B[1])/den;
   if(z>=0&&z<=1&&mag(add(A,scale(B,sign*z)))<1e-9){zeroT=z;ts.push(z);}}
  ts.sort((a,b)=>a-b);const points=ts.map(evalStep);
  return {evalStep,points,ts,zeroT,theta:th,phaseA:f,phaseB:g,loopPhase:th+2*g,delta:mag(B)?lane(r,settings.model):0,settings};
 }
 const gap=(x,y)=>Math.hypot(...x.vector.map((v,i)=>v-y.vector[i]));
 return {maps,prime,parse,lane,base,theta,pair,make,gap,mag,TAU,PI};
})();if(typeof module!=='undefined')module.exports=PDCPaths;
