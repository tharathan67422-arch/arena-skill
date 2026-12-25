// ---------- S02 เห็นหน้า ----------
function s02F(c,x,y,s,o={}){const T=o.T||0,m=o.o??.2,J=m*170,lk=o.look||[0,0],tw=o.tw??1,R=RNG(12),j=(a,k)=>Math.sin(T*(k||13)+a*7)*tw*1.6;c.save();c.translate(x,y);c.rotate((o.r||0)+Math.sin(T*1.1)*.02);c.scale(s,s);
 const SK='#aeb6a6',SD='#6c766f',DP='#262d30',I='#07090b';
 // คอ
 shp(c,[[-46,120+J*.3],[-40,330],[-96,470],[96,470],[40,330],[46,120+J*.3]],SD,5);for(const a of[-24,-8,9,25])tap(c,[[a,150+J*.5],[a*1.1,260],[a*2,420]],7,3,'rgba(20,26,28,.65)');
 // กะโหลกยาว
 const H_=[[0,-262],[62,-250],[108,-196],[122,-116],[104,-40],[92,16],[80,70+J*.35],[62,128+J*.8],[34,166+J],[0,178+J],[-34,168+J],[-64,128+J*.8],[-84,68+J*.35],[-96,14],[-108,-42],[-124,-118],[-106,-200],[-58,-252]];
 shp(c,H_,SK,7);clipIn(c,H_,()=>{c.fillStyle=lg(c,-130,0,130,0,[0,'rgba(240,248,232,.35)'],[.4,'rgba(0,0,0,0)'],[1,'rgba(14,20,26,.72)']);c.fillRect(-160,-300,320,760);
  // แก้มตอบ
  for(const k of[-1,1]){c.fillStyle='rgba(30,38,40,.72)';c.beginPath();c.moveTo(k*96,-10);c.quadraticCurveTo(k*44,36,k*56,110+J*.6);c.quadraticCurveTo(k*84,120+J*.5,k*110,40);c.fill();tap(c,[[k*30,-14],[k*70,4],[k*104,-22]],10,3,'rgba(228,236,220,.4)')}
  // เส้นเลือด รอยย่น
  for(let i=0;i<13;i++){const a=(R()-.5)*170,b=-250+R()*110;tap(c,[[a,b],[a+(R()-.5)*30,b+30],[a+(R()-.5)*46,b+58+R()*30]],3.2,.8,i%3?'rgba(52,66,78,.6)':'rgba(96,48,58,.5)')}for(let i=0;i<5;i++)ln(c,[[-62+i*4,-196+i*13],[0,-206+i*14],[62-i*4,-194+i*13]],2.4,'rgba(34,42,44,.45)');
  for(let i=0;i<70;i++){c.fillStyle=`rgba(30,38,36,${R()*.25})`;c.beginPath();c.arc((R()-.5)*230,-250+R()*400,1+R()*3.4,0,7);c.fill()}});
 // เบ้าตา ตาไม่เท่ากัน ไม่มีเปลือกตา
 for(const [k,r] of[[-1,29],[1,23]]){const ex=k*50,ey=-66+(k>0?7:0);c.fillStyle=rg(c,ex,ey+6,74,[0,'rgba(4,5,8,1)'],[.62,'rgba(8,9,13,.95)'],[1,'rgba(14,18,22,0)']);c.fillRect(ex-80,ey-74,160,160);c.fillStyle='#030406';c.beginPath();c.ellipse(ex,ey+3,r*1.62,r*1.7,k*-.18,0,7);c.fill();tap(c,[[ex-k*38,ey-30],[ex,ey-52],[ex+k*46,ey-22]],15,5,'#8d968a');c.fillStyle=rg(c,ex-6,ey-8,r,[0,'#f8f6e4'],[.62,'#d9d6bd'],[.86,'#a58f7e'],[1,'#5b3434']);c.beginPath();c.arc(ex,ey,r*.94,0,7);c.fill();for(let i=0;i<9;i++){const a=i*.7+k;tap(c,[[ex+Math.cos(a)*r*.9,ey+Math.sin(a)*r*.9],[ex+Math.cos(a+.16)*r*.62,ey+Math.sin(a+.16)*r*.62],[ex+Math.cos(a)*r*.44,ey+Math.sin(a)*r*.44]],2.2,.5,'rgba(150,40,44,.75)')}
  const px=ex+lk[0]*r*.42+j(k),py=ey+lk[1]*r*.42+j(k+3,17);c.fillStyle='rgba(120,128,112,.7)';c.beginPath();c.arc(px,py,r*.27,0,7);c.fill();c.fillStyle='#040506';c.beginPath();c.arc(px,py,r*.13,0,7);c.fill();c.fillStyle='rgba(255,255,255,.9)';c.beginPath();c.arc(ex-r*.36,ey-r*.38,r*.13,0,7);c.fill();for(let i=0;i<3;i++)ln(c,[[ex-r*1.1,ey+r*(1.25+i*.24)],[ex,ey+r*(1.5+i*.26)],[ex+r*1.1,ey+r*(1.2+i*.24)]],2.6,'rgba(28,34,38,.6)')}
 // จมูกเหลือแค่ช่อง
 for(const k of[-1,1])tap(c,[[k*7,-18],[k*13,4],[k*9,18]],7,2,'#0d0f12');
 // ปากฉีกยาวลง ข้างในมีปากซ้อน (เสียงที่มันเอาไป)
 const mw=52+m*12,M=[[-mw,48],[-mw*.6,36],[0,40],[mw*.6,36],[mw,48],[mw*.92,60+J*.5],[mw*.6,86+J*.94],[0,98+J],[-mw*.6,86+J*.94],[-mw*.92,60+J*.5]];shp(c,M,'#08070a',7);
 clipIn(c,M,()=>{c.fillStyle=rg(c,0,70+J*.5,90+J*.4,[0,'rgba(108,22,34,.85)'],[.6,'rgba(48,10,18,.8)'],[1,'rgba(4,3,6,0)']);c.fillRect(-90,20,180,300);
  if(m>.3)for(const [a,b,q,p] of[[-21,.36,1,0],[20,.45,.9,2],[-3,.62,1.15,4],[-24,.76,.7,1],[23,.74,.72,3]]){const Y=48+J*b+8,w=15*q*m*1.2,h=(3+7*Math.abs(Math.sin(T*8+p)))*q*m*1.2;c.fillStyle='#7d3f42';c.beginPath();c.ellipse(a,Y,w*1.25,h*1.5+3,0,0,7);c.fill();c.fillStyle='#0b0305';c.beginPath();c.ellipse(a,Y,w,h,0,0,7);c.fill();c.fillStyle='#cfc7ad';for(let i=-2;i<3;i++)c.fillRect(a+i*w*.36-w*.14,Y-h,w*.28,h*.55)}
  for(let i=0;i<9;i++){const a=-mw+8+i*(mw*2-16)/8,L=18+R()*17,w=6.4;shp(c,[[a-w,34,1],[a+w,34,1],[a+w*.55,44+L,1],[a,49+L+R()*8,1],[a-w*.6,43+L,1]],i%3?'#d8d0b2':'#b9a982',2.4)}for(let i=0;i<8;i++){const a=-mw*.68+i*mw*1.36/7,L=14+R()*17,yb=100+J-Math.abs(i-3.5)*Math.abs(i-3.5)*(1.6+m*4.4);shp(c,[[a-5.4,yb+12,1],[a+5.4,yb+12,1],[a+3,yb-L,1],[a-2,yb-L-5,1]],i%2?'#cdc4a4':'#ad9d79',2.4)}});
 // ด้ายมุ้งเย็บปาก ขาดเมื่ออ้า
 for(let i=0;i<6;i++){const a=-40+i*16,sn=m>.35+i%3*.14;if(!sn)tap(c,[[a,30],[a+3+j(i),62+J*.4],[a-2,100+J*.92]],2.6,2.2,'#dfe8dc');else{tap(c,[[a,30],[a+6+j(i),50],[a+12+j(i,9)*2,70]],2.6,1,'#dfe8dc');tap(c,[[a,104+J*.94],[a+5,88+J*.9],[a-6+j(i,8)*2,74+J*.86]],2.6,1,'#dfe8dc')}}
 // ผมเปียกบางๆ
 for(let i=0;i<13;i++){const k=i%2?1:-1,a=k*(22+R()*82),l=190+R()*300;tap(c,[[a*.5,-256],[a*1.08,-176],[k*(104+R()*24),-60],[k*(96+R()*38)+j(i,2)*3,-60+l]],7,1.4,I)}
 c.restore()}
// มุ้งแหวกออก (ซ้าย/ขวา) p = 0..1
function curt(c,T,p){for(const k of[-1,1]){const E=y=>960+k*(20+p*(330+Math.sin(y*.004+1)*130)+Math.sin(y*.012+T*2)*14),X=k<0?-60:W+60,P=[[X,-40,1]];for(let y=-40;y<=H+40;y+=90)P.push([E(y),y]);P.push([X,H+40,1]);const D=[...P];shp(c,D,'#9fadA6'.toLowerCase(),6);clipIn(c,D,()=>{for(let i=0;i<11;i++){const u=i/10;c.fillStyle=`rgba(${i%2?'30,42,50':'236,244,232'},${i%2?.38:.2})`;c.beginPath();for(let y=-40;y<=H+40;y+=60)c.lineTo(mix(E(y),X,u*.95),y);for(let y=H+40;y>=-40;y-=60)c.lineTo(mix(E(y),X,u*.95+.05),y);c.fill()}c.strokeStyle='rgba(38,52,58,.42)';c.lineWidth=1.7;for(let i=0;i<54;i++){const u=i/54;c.beginPath();for(let y=-40;y<=H+40;y+=60){const q=mix(E(y),X,u);y<0?c.moveTo(q,y):c.lineTo(q,y)}c.stroke()}for(let y=-40;y<H+40;y+=19){c.beginPath();c.moveTo(X,y);c.quadraticCurveTo((X+E(y))/2,y+16,E(y),y+Math.sin(y)*3);c.stroke()}c.fillStyle=lg(c,X,0,960,0,[0,'rgba(6,10,16,.75)'],[1,'rgba(6,10,16,.05)']);c.fillRect(Math.min(X,960),-40,1100,H+80)})}}
