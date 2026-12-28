/* PDC independent experiment: pure functions, no browser dependency. */
const PDC = (() => {
  const gcd=(a,b)=>{a=Math.abs(a);while(b){let t=a%b;a=b;b=t;}return a||1;};
  function rat(a,b=1){const g=gcd(a,b);a/=g;b/=g;return {a,b,q:a/b,key:b===1?String(a):a+"/"+b};}
  function primesTo(N){const s=new Uint8Array(N+1);s.fill(1,2);for(let p=2;p*p<=N;p++)if(s[p])for(let j=p*p;j<=N;j+=p)s[j]=0;const P=[];for(let i=2;i<=N;i++)if(s[i])P.push(i);return {P,s};}
  const {P:primes,s:isPrime}=primesTo(100000);
  const lanes=new Int8Array(isPrime.length);let pc=0;
  for(let i=1;i<lanes.length;i++){if(isPrime[i])pc++;else if(i>1)lanes[i]=pc%2===0?-1:1;}
  const cmp=(u,v)=>u.a*v.b-v.a*u.b;
  const lower=(arr,r)=>{let l=0,h=arr.length;while(l<h){let m=(l+h)>>1;if(cmp(arr[m],r)<0)l=m+1;else h=m;}return l;};
  const upper=(arr,r)=>{let l=0,h=arr.length;while(l<h){let m=(l+h)>>1;if(cmp(arr[m],r)<=0)l=m+1;else h=m;}return l;};
  const half=rat(1,2);
  const allows=(opt,i)=>opt===1||(opt===2&&i>0)||(opt===3&&i%2===0)||(opt===4&&i%2===1);
  function makeAnchors(opt,source,K){
    const byKey=new Map(),add=(r,kind,family,index)=>{
      let a=byKey.get(r.key);
      if(!a){a={...r,ratio:false,reciprocal:false,family:0,pairIndex:null};byKey.set(r.key,a);}
      a[kind]=true;if(kind==='ratio'){a.family=family;a.pairIndex=index;}
    };
    if(source!=='reciprocal'){
      if(allows(opt,0))add(half,'ratio',0,0);
      for(let i=1;i<K;i++)if(allows(opt,i))add(rat(primes[i-1],primes[i]),'ratio',i%2?1:-1,i);
    }
    if(source!=='ratios')for(let i=0;i<K;i++)add(rat(1,primes[i]),'reciprocal',0,null);
    const sorted=[...byKey.values()].sort(cmp);
    return {sorted,byKey};
  }
  function baseline(r){if(r.b===1)return lanes[r.a];const n=Math.floor(r.q),t=(r.a-n*r.b)/r.b;return (1-t)*lanes[n]+t*lanes[n+1];}
  // Gate orientation anchored to 1/2: a fixed reference even when not selected.
  // Immediately above 1/2 = left. Each crossed gate flips sign.
  function gateLane(r,anchors){
    if(anchors.byKey.has(r.key))return 0;
    const A=anchors.sorted;
    const crossings=cmp(r,half)>=0?lower(A,r)-upper(A,half):upper(A,half)-upper(A,r);
    return Math.abs(crossings)%2?1:-1;
  }
  function lane(r,anchors,layout){
    if(r.q>=1||layout==='baseline'||layout==='center')return baseline(r);
    if(layout==='split')return anchors.byKey.get(r.key)?.family||0;
    return gateLane(r,anchors);
  }
  const midpoint=(u,v)=>rat(u.a*v.b+v.a*u.b,2*u.b*v.b);
  function controls(anchors,layout){
    let A=[{...rat(0),x:0},...(layout==='baseline'?[]:anchors.sorted.map(a=>({...a,x:layout==='split'?a.family:0}))),{...rat(1),x:0}];
    if(layout==='gates'){
      const B=[];for(let j=0;j<A.length-1;j++){B.push(A[j]);const m=midpoint(A[j],A[j+1]);B.push({...m,x:gateLane(m,anchors)});}B.push(A.at(-1));A=B;
    }
    return A;
  }
  function makeModel(opt,source,K,layout){
    const anchors=makeAnchors(opt,source,K);
    return {opt,source,K,layout,anchors,controls:controls(anchors,layout)};
  }
  function sample(model,D,end,start=0){
    const M=new Map();
    const add=(r)=>{if(r.q>0&&r.q>=start&&r.q<=end)M.set(r.key,r);};
    for(let n=Math.max(0,Math.floor(start));n<=Math.ceil(end);n++){
      if(n>0)add(rat(n));
      for(let d=2;d<=D;d++)for(let k=1;k<d;k++)if(gcd(k,d)===1)add(rat(n*d+k,d));
    }
    if(model.layout!=='baseline')for(const a of model.anchors.sorted)add(a);
    return [...M.values()].sort(cmp).map(r=>{
      const a=model.layout==='baseline'?undefined:model.anchors.byKey.get(r.key);
      const kind=r.b===1?(r.a===1?'unit':isPrime[r.a]?'prime':'composite'):a?(a.reciprocal&&a.ratio?'both':a.reciprocal?'reciprocal':a.family===-1?'left':a.family===1?'right':'seed'):'fraction';
      return {...r,x:lane(r,model.anchors,model.layout),kind,anchor:a||null};
    });
  }
  const A=2.1,d=0.85;
  function surface(q,x,stage,sign,M){
    if(stage==='flat')return [sign*x,0,q];
    if(stage==='long'){
      const t=2*Math.PI*(q-1)/M;
      return [sign*(-A+d*x),Math.cos(t),Math.sin(t)];
    }
    const t=Math.PI*x/2;
    return [sign*Math.sin(t),sign*Math.cos(t),q];
  }
  const lerp=(a,b,t)=>a.map((v,j)=>v+t*(b[j]-v));
  function coord(p,model,stage,method,sign=1,M=23){
    if(stage==='flat'||method==='surface'||p.b===1)return surface(p.q,p.x,stage,sign,M);
    if(method==='track'){
      // Linear chord over the wrapped coordinate, leaving the other coordinate intact.
      if(stage==='long'){const n=Math.floor(p.q);return lerp(surface(n,p.x,stage,sign,M),surface(n+1,p.x,stage,sign,M),p.q-n);}
      const l=Math.floor(p.x),h=Math.ceil(p.x);if(l===h)return surface(p.q,p.x,stage,sign,M);
      return lerp(surface(p.q,l,stage,sign,M),surface(p.q,h,stage,sign,M),p.x-l);
    }
    // Anchor chords: integers above 1; explicit ratio/reciprocal controls below 1.
    // Gate intervals use a midpoint side control to preserve the excursion.
    let u,v;
    if(p.q>=1){let n=Math.floor(p.q);u={...rat(n),x:lanes[n]};v={...rat(n+1),x:lanes[n+1]};}
    else{
      const C=model.controls,j=lower(C,p);
      if(j<C.length&&cmp(C[j],p)===0)return surface(p.q,C[j].x,stage,sign,M);
      u=C[j-1];v=C[j];
    }
    // Compute the interpolation parameter from exact rational differences.
    // Convert only the final numerator/denominator to floating point for coordinates.
    const pa=BigInt(p.a),pb=BigInt(p.b),ua=BigInt(u.a),ub=BigInt(u.b),va=BigInt(v.a),vb=BigInt(v.b);
    const t=Number((pa*ub-ua*pb)*vb)/Number((va*ub-ua*vb)*pb);
    return lerp(surface(u.q,u.x,stage,sign,M),surface(v.q,v.x,stage,sign,M),t);
  }
  const radius=(p,stage)=>stage==='long'?Math.hypot(p[1],p[2]):Math.hypot(p[0],p[1]);
  function axisContacts(model){
    if(model.layout!=='split')return [];
    const C=model.controls,result=[];
    for(let i=0;i<C.length-1;i++)if(C[i].x*C[i+1].x===-1){
      const r=midpoint(C[i],C[i+1]);result.push({...r,left:C[i].key,right:C[i+1].key});
    }
    return result;
  }
  return {gcd,rat,cmp,primes,isPrime,lanes,allows,makeAnchors,makeModel,sample,lane,baseline,gateLane,controls,surface,coord,radius,axisContacts,A,d};
})();
if(typeof module!=='undefined'&&module.exports)module.exports=PDC;
