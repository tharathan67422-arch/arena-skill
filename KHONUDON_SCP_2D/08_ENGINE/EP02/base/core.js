const W=1920,H=1080,PI=Math.PI;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),mix=(a,b,t)=>a+(b-a)*t,ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)};
function RNG(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
const mk=(w=W,h=H)=>{const k=new OffscreenCanvas(w,h);return k.getContext('2d')};
const INK='#0d1016';
function path(c,p,close){ // Catmull-Rom ผ่านทุกจุด ; จุดที่มี [x,y,1] คือมุมแหลม
  const n=p.length,g=i=>close?p[(i+n)%n]:p[cl(i,0,n-1)];c.beginPath();c.moveTo(p[0][0],p[0][1]);
  for(let i=0;i<(close?n:n-1);i++){const a=g(i-1),b=g(i),d=g(i+1),e=g(i+2),k=1/6;
    const c1=b[2]?[b[0],b[1]]:[b[0]+(d[0]-a[0])*k,b[1]+(d[1]-a[1])*k],c2=d[2]?[d[0],d[1]]:[d[0]-(e[0]-b[0])*k,d[1]-(e[1]-b[1])*k];
    c.bezierCurveTo(c1[0],c1[1],c2[0],c2[1],d[0],d[1])}
  if(close)c.closePath()}
function shp(c,p,fill,lw=4,ink=INK){path(c,p,1);if(fill){c.fillStyle=fill;c.fill()}if(lw){c.lineWidth=lw;c.strokeStyle=ink;c.lineJoin='round';c.stroke()}}
function ln(c,p,lw=3,ink=INK){path(c,p,0);c.lineWidth=lw;c.strokeStyle=ink;c.lineCap='round';c.lineJoin='round';c.stroke()}
function tap(c,p,w0,w1,col){ // เส้นปลายเรียว
  const N=22,pts=[];for(let i=0;i<=N;i++){const u=i/N*(p.length-1),k=Math.min(p.length-2,Math.floor(u)),f=u-k,a=p[Math.max(0,k-1)],b=p[k],d=p[k+1],e=p[Math.min(p.length-1,k+2)];
    const q=j=>.5*((2*b[j])+(-a[j]+d[j])*f+(2*a[j]-5*b[j]+4*d[j]-e[j])*f*f+(-a[j]+3*b[j]-3*d[j]+e[j])*f*f*f);pts.push([q(0),q(1)])}
  c.beginPath();const L=[],R=[];pts.forEach((q,i)=>{const a=pts[Math.max(0,i-1)],b=pts[Math.min(N,i+1)],an=Math.atan2(b[1]-a[1],b[0]-a[0])+PI/2,w=mix(w0,w1,i/N)/2;L.push([q[0]+Math.cos(an)*w,q[1]+Math.sin(an)*w]);R.push([q[0]-Math.cos(an)*w,q[1]-Math.sin(an)*w])});
  L.concat(R.reverse()).forEach((q,i)=>i?c.lineTo(...q):c.moveTo(...q));c.closePath();c.fillStyle=col;c.fill()}
function limb(c,p,w0,w1,col){for(const [e,k] of[[7,INK],[0,col]]){tap(c,p,w0+e,w1+e,k);c.fillStyle=k;c.beginPath();c.arc(p[0][0],p[0][1],(w0+e)/2,0,7);c.fill();c.beginPath();const q=p[p.length-1];c.arc(q[0],q[1],(w1+e)/2,0,7);c.fill()}}
function clipIn(c,p,f){c.save();path(c,p,1);c.clip();f();c.restore()}
function lg(c,x0,y0,x1,y1,...s){const g=c.createLinearGradient(x0,y0,x1,y1);s.forEach(([o,k])=>g.addColorStop(o,k));return g}
function rg(c,x,y,r,...s){const g=c.createRadialGradient(x,y,0,x,y,r);s.forEach(([o,k])=>g.addColorStop(o,k));return g}
function glow(c,x,y,r,col,a=1){c.save();c.globalCompositeOperation='lighter';c.globalAlpha*=a;c.fillStyle=rg(c,x,y,r,[0,col],[.35,col.replace(/[\d.]+\)$/,'0.25)')],[1,col.replace(/[\d.]+\)$/,'0)')]);c.fillRect(x-r,y-r,2*r,2*r);c.restore()}
// พื้นผิวพู่กัน
const TEX=(()=>{const k=mk(1024,1024),r=RNG(5);for(let i=0;i<2600;i++){const x=r()*1024,y=r()*1024,l=20+r()*130,a=(r()-.5)*.7;k.strokeStyle=r()<.5?`rgba(0,0,0,${r()*.09})`:`rgba(255,255,255,${r()*.06})`;k.lineWidth=2+r()*16;k.lineCap='round';k.beginPath();k.moveTo(x,y);k.quadraticCurveTo(x+l/2,y+a*40,x+l,y+a*70);k.stroke()}return k.canvas})();
function paint(c,x,y,w,h,a=1){c.save();c.globalAlpha=a;c.globalCompositeOperation='overlay';c.fillStyle=c.createPattern(TEX,'repeat');c.fillRect(x,y,w,h);c.globalCompositeOperation='multiply';c.globalAlpha=a*.5;c.fillRect(x,y,w,h);c.restore()}
const GR=[0,1,2,3,4,5].map(s=>{const k=mk(480,270),d=k.createImageData(480,270),r=RNG(s+9);for(let i=0;i<d.data.length;i+=4){const v=r()*255;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=255}k.putImageData(d,0,0);return k.canvas});
const cache={};function memo(k,w,h,f){if(!cache[k]){const x=mk(w,h);f(x);cache[k]=x.canvas}return cache[k]}
// ตัวละครบนเลเยอร์แยก: ลงแสงรวม + ขอบไฟ (rim)
const LA=mk(),LB=mk();
function actor(c,draw,o={}){LA.setTransform(1,0,0,1,0,0);LA.globalCompositeOperation='source-over';LA.globalAlpha=1;LA.clearRect(0,0,W,H);LA.save();draw(LA);LA.restore();LA.setTransform(1,0,0,1,0,0);
  if(o.tint){LA.globalCompositeOperation='source-atop';for(const t of [].concat(o.tint)){LA.save();LA.globalCompositeOperation='multiply';/*จำกัดในเงา*/LA.restore();
      LB.globalCompositeOperation='source-over';LB.clearRect(0,0,W,H);LB.drawImage(LA.canvas,0,0);LB.globalCompositeOperation='source-in';LB.fillStyle=typeof t=='function'?t(LB):t;LB.fillRect(0,0,W,H);LA.globalCompositeOperation='multiply';LA.drawImage(LB.canvas,0,0)}}
  for(const r of o.rim||[]){LB.globalCompositeOperation='source-over';LB.globalAlpha=1;LB.clearRect(0,0,W,H);LB.drawImage(LA.canvas,0,0);LB.globalCompositeOperation='source-in';LB.fillStyle=r.c;LB.fillRect(0,0,W,H);LB.globalCompositeOperation='destination-out';LB.filter=`blur(${r.b??2}px)`;LB.drawImage(LA.canvas,r.x,r.y);LB.filter='none';/*RIMFIX*/if(r.y<0)LB.clearRect(0,H+r.y-12,W,40);LA.globalCompositeOperation='lighter';LA.globalAlpha=r.a??1;LA.drawImage(LB.canvas,0,0);LA.globalAlpha=1}
  LA.globalCompositeOperation='source-over';c.drawImage(LA.canvas,0,0)}
function rain(c,t,n=170,a=.33,len=1,seed=1){const r=RNG(seed);c.save();c.lineCap='round';for(let i=0;i<n;i++){const z=.4+r()*1.2,sp=1900*z,x0=r()*(W+500),y0=r()*(H+200),y=(y0+sp*t)%(H+200)-100,x=(x0+(y0+sp*t)*.17)%(W+300)-150;c.strokeStyle=`rgba(175,200,220,${a*z*(.4+r()*.6)})`;c.lineWidth=1+z*1.1;c.beginPath();c.moveTo(x,y);c.lineTo(x+9*z*len,y+52*z*len);c.stroke()}c.restore()}
function splash(c,t,y0,y1,n=46,seed=3){for(let i=0;i<n;i++){const r=RNG(seed*999+i*77),T=.45,ph=(t/T+r());const k=Math.floor(ph),f=ph-k,q=RNG(i*131+k*17+seed),x=q()*W,y=mix(y0,y1,q()),s=.35+(y-y0)/(y1-y0+1);c.strokeStyle=`rgba(180,205,220,${.45*(1-f)})`;c.lineWidth=1.6*s;c.beginPath();c.ellipse(x,y,26*f*s+2,7*f*s+1,0,0,7);c.stroke()}}
function fog(c,t,y,h,a=.16,col='120,150,165'){c.save();for(let i=0;i<7;i++){const x=((i*370+t*(16+i*3))%2500)-300,yy=y+Math.sin(i*2.1)*h*.3;c.save();c.translate(x,yy);c.scale(1,h/420);c.fillStyle=rg(c,0,0,420,[0,`rgba(${col},${a})`],[1,`rgba(${col},0)`]);c.fillRect(-420,-420,840,840);c.restore()}c.restore()}
const BL=mk(480,270);
function grade(c,f,o={}){BL.globalCompositeOperation='source-over';BL.filter='blur(7px) brightness(1.15)';BL.drawImage(c.canvas,0,0,480,270);BL.filter='none';c.save();c.setTransform(1,0,0,1,0,0);c.globalCompositeOperation='screen';c.globalAlpha=.2;c.drawImage(BL.canvas,0,0,W,H);
  c.globalCompositeOperation='multiply';c.globalAlpha=1;c.fillStyle=rg(c,W/2,H/2,1180,[0,'rgba(255,255,255,1)'],[.55,'rgba(235,238,242,1)'],[1,`rgba(70,80,100,1)`]);c.fillRect(0,0,W,H);
  c.globalCompositeOperation='overlay';c.globalAlpha=.05;c.imageSmoothingEnabled=false;c.drawImage(GR[(f>>1)%6],0,0,W,H);c.restore()}
const pulse=t=>{const p=(t%2)/2;return Math.pow(Math.max(0,Math.sin(p*PI*2)),1.4)};
const cam=(c,x,y,z,f)=>{c.save();c.translate(W/2,H/2);c.scale(z,z);c.translate(-W/2-x,-H/2-y);f();c.restore()};
