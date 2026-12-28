/* Added coordinates only. The copied PDC module is never mutated. */
const PhaseLift=(()=>{
 const TAU=2*Math.PI;
 const height=(r,map='angular')=>map==='angular'?2*Math.atan(r)/Math.PI:r/(1+r);
 const angle=(r,map='angular')=>Math.PI*(1-height(r,map));
 function orientedPair(q,phi){
  const norm=Math.hypot(q,1);
  const p=[Math.cos(phi),Math.sin(phi)];
  return {a:[q/norm*p[0],q/norm*p[1]],b:[p[0]/norm,p[1]/norm]};
 }
 function fromT(t,phi){
  const a=Math.sin(t),b=Math.cos(t),c=Math.cos(phi),s=Math.sin(phi);
  return {a:[a*c,a*s],b:[b*c,b*s]};
 }
 function uv(pair){
  const {a,b}=pair,k=Math.SQRT1_2;
  return {u:[k*(b[0]-a[1]),k*(b[1]+a[0])],v:[k*(b[0]+a[1]),k*(b[1]-a[0])]};
 }
 function project(pair){
  const {u,v}=uv(pair),w=1-v[1];
  return [u[0]/w,u[1]/w,v[0]/w];
 }
 const projection=(t,phi)=>project(fromT(t,phi));
 function bridge(t,sign,branch,antipode,map='angular'){
  // t=absolute arctan magnitude, exact endpoint parametrization.
  const h=map==='angular'?2*t/Math.PI:Math.sin(t)/(Math.sin(t)+Math.cos(t));
  return fromT(sign*t,branch*Math.PI*(1-h)+(antipode?Math.PI:0));
 }
 function attach(P,q,point,phi){return {q,base:[...point],phase:[Math.cos(phi),Math.sin(phi)],pair:orientedPair(q,phi)};}
 function base(state){return [...state.base];}
 function phases(q,map='angular',mode='closed'){
  const th=angle(Math.abs(q),map);
  if(mode==='twin')return q<0?[th,-th]:[0];
  if(mode==='closed')return [th,-th,Math.PI+th,Math.PI-th];
  if(mode==='full')return [0,Math.PI,th,-th,Math.PI+th,Math.PI-th];
  return [0,Math.PI];
 }
 return {TAU,height,angle,orientedPair,fromT,uv,project,projection,bridge,attach,base,phases};
})();
if(typeof module!=='undefined'&&module.exports)module.exports=PhaseLift;
