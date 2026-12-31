(()=>{let vt=0,q=[],ts=[],id=1,seed=__SEED__;
Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296};
performance.now=()=>vt*1000;window.requestAnimationFrame=f=>{q.push(f);return id++};
window.setTimeout=(f,ms=0)=>{ts.push([vt+ms/1000,f,++id]);return id};window.clearTimeout=i=>{ts=ts.filter(t=>t[2]!==i)};
window.__step=dt=>{vt+=dt;const due=ts.filter(t=>t[0]<=vt);ts=ts.filter(t=>t[0]>vt);due.forEach(t=>t[1]());const r=q;q=[];r.forEach(f=>f(vt*1000));return vt};
let oc=null;window.AudioContext=function(){oc=new OfflineAudioContext(1,48000*100,48000);Object.defineProperty(oc,'currentTime',{get:()=>vt});Object.defineProperty(oc,'state',{get:()=>'running'});oc.resume=()=>Promise.resolve();return oc};
window.__audio=async()=>{if(!oc)return'';const b=await oc.startRendering(),d=b.getChannelData(0),n=Math.min(d.length,Math.ceil(vt*48000)),a=new Int16Array(n);for(let i=0;i<n;i++)a[i]=Math.max(-1,Math.min(1,d[i]*.8))*32767;const u=new Uint8Array(a.buffer);let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode.apply(null,u.subarray(i,i+32768));return btoa(s)}})();
