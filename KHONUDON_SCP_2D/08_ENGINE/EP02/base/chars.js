// ---------- ใบหน้า: หน่วย = กว้างหน้า ~176, ตา y=0, คาง y~146 ----------
const SPEC={
 meen:{skin:'#e3b792',sh:'#b57f63',jaw:[[-86,-46],[-86,16],[-76,68],[-44,112],[-10,133],[10,133],[44,112],[76,68],[86,16],[86,-46]],eye:[53,32],iris:'#3a2418',brow:7,browc:'#17161b',hair:'#15161d',hl:'#3d4a60',lip:'#a85c50'},
 chai:{skin:'#cf9a72',sh:'#99684d',jaw:[[-94,-46],[-95,24],[-88,84],[-60,132],[-18,150],[18,150],[60,132],[88,84],[95,24],[94,-46]],eye:[38,16],iris:'#2a1a12',brow:12,browc:'#2a2a2e',hair:'#24262b',hl:'#6e7682',lip:'#8c5244',old:1},
 inj:{skin:'#d8ad8b',sh:'#9b715c',jaw:[[-84,-46],[-83,14],[-70,66],[-50,120],[-14,150],[14,150],[50,120],[70,66],[83,14],[84,-46]],eye:[40,19],iris:'#2c2019',brow:9,browc:'#1b1a1c',hair:'#17171b',hl:'#36404c',lip:'#8f5f55',gaunt:1}};
function eye(c,S,sx,far,st){const [w0,h0]=S.eye,w=w0*(far?.86:1)/2*1.02,op=cl((st.open??1)*(1-(st.blink||0)),0,1.5),h=h0*op,y=0,lx=(st.look?.[0]||0),ly=(st.look?.[1]||0);c.save();c.translate(sx,0);const o=sx<0?-1:1; // o: ทิศหางตา
  const inn=-o*w,out=o*w;
  if(op<.16){ln(c,[[inn,4],[0,11],[out,3]],5.5);ln(c,[[out*.5,8],[out*1.12,9]],3);if(st.squeeze){ln(c,[[inn*.7,-6],[inn*1.15,-14]],3,S.sh);ln(c,[[out,-3],[out*1.35,-10]],3,S.sh);ln(c,[[out,10],[out*1.35,16]],3,S.sh)}c.restore();return}
  const up=[[inn,h*.26],[inn*.45,-h*.42],[out*.25,-h*.56],[out*.8,-h*.3],[out,h*.02]],lo=[[out*.7,h*.34],[0,h*.46],[inn*.6,h*.42]];
  path(c,up.concat(lo),1);c.fillStyle='#e9e6e0';c.fill();c.save();c.clip();
  const ir=w*.5,ix=lx*w*.46,iy=ly*h*.3-h*.04;c.fillStyle=lg(c,0,iy-ir,0,iy+ir,[0,'#0c0808'],[.5,S.iris],[1,'#7a563c']);c.beginPath();c.ellipse(ix,iy,ir*.86,ir*1.02,0,0,7);c.fill();c.lineWidth=2.4;c.strokeStyle='#0b0808';c.stroke();
  c.fillStyle='#050406';c.beginPath();c.ellipse(ix,iy,ir*.36*(st.pin||1),ir*.42*(st.pin||1),0,0,7);c.fill();c.fillStyle='rgba(20,22,34,.38)';c.fillRect(-w*1.2,-h,w*2.4,h*.72);
  c.fillStyle='rgba(255,255,255,.95)';c.beginPath();c.ellipse(ix-ir*.32,iy-ir*.36,ir*.22,ir*.27,0,0,7);c.fill();c.fillStyle='rgba(200,220,255,.5)';c.beginPath();c.arc(ix+ir*.34,iy+ir*.45,ir*.13,0,7);c.fill();c.restore();
  // เปลือกตาบนหนา ขนตาเรียว
  tap(c,[[inn*1.03,h*.28],[inn*.45,-h*.44],[out*.25,-h*.6],[out*.8,-h*.34],[out*1.18,-h*.1-2]],3.2,S===SPEC.meen?7.5:5.5,INK);
  if(S===SPEC.meen){tap(c,[[out*.7,-h*.42],[out*1.18,-h*.52]],4,.6,INK);tap(c,[[out*.92,-h*.22],[out*1.34,-h*.28]],4,.6,INK)}
  ln(c,[[inn*.7,-h*.72-3],[out*.2,-h*.92-5],[out*.95,-h*.62-3]],2.2,S.sh);ln(c,lo.slice(0,2).concat([[inn*.3,h*.5]]),1.8,'#6b4438');
  c.globalAlpha=S===SPEC.meen?.35:1;ln(c,[[inn*.6,h*.72+5],[0,h*.82+6],[out*.5,h*.7+5]],2,S.sh);c.globalAlpha=1;c.restore()}
function mouth(c,S,x,y,o){ // o: เปิดปาก 0..1.4
  if(o.m<.12){const k=o.smile||0;ln(c,[[x-21,y-k*5+(o.sad||0)*4],[x-7,y+1.5],[x+7,y+1.5],[x+21,y-k*5+(o.sad||0)*4]],3.2,'#4c2420');ln(c,[[x-9,y+12],[x+9,y+12]],2.4,S.sh)}
  else{const h=9+o.m*20,w=19+o.m*4-(o.round||0)*7,p=[[x-w,y-1,1],[x-w*.4,y-4],[x+w*.4,y-4],[x+w,y-1,1],[x+w*.62,y+h*.78],[x,y+h],[x-w*.62,y+h*.78]];path(c,p,1);c.fillStyle='#3c1115';c.fill();c.save();c.clip();c.fillStyle='#e8e2da';c.beginPath();c.ellipse(x,y-4,w*.74,5+o.m*4,0,0,7);c.fill();c.fillStyle='#9c4a49';c.beginPath();c.ellipse(x,y+h*1.05,w*.62,h*.42,0,0,7);c.fill();c.restore();path(c,p,1);c.lineWidth=3;c.strokeStyle='#40191a';c.stroke();ln(c,[[x-9,y+h+7],[x+9,y+h+7]],2.4,S.sh)}}
function head(c,who,st={}){const S=SPEC[who],t=st.turn||0,p=st.pitch||0,fx=t*24,fy=p*20;
  c.save();c.rotate(st.tilt||0);if(who=='meen')c.scale(1.02,.965);
  // หู
  for(const s of[-1,1]){const hide=s*t>.5;if(!hide)shp(c,[[s*82,-14],[s*102,-24],[s*106,6],[s*96,40],[s*80,44]],S.skin,3.4);if(!hide)ln(c,[[s*96,-10],[s*92,10],[s*88,28]],2.2,S.sh)}
  const jaw=S.jaw.map(([x,y])=>[x*(x*t>0?1-.1*Math.abs(t):1)+(y>60?t*9:0),y+(y>60?fy*.35:0)]),face=[[0,-150]].concat([[70,-120]],jaw.slice().reverse(),[[-70,-120]]);
  shp(c,face,S.skin,4.4);
  clipIn(c,face,()=>{ // เงาเซล
    const s=st.side??1;c.fillStyle=S.sh;c.globalAlpha=.8;path(c,[[s*30+fx,-160],[s*40+fx,-40],[s*56+fx*.6,10],[s*52+fx*.4,56],[s*30+fx*.4,96],[s*24,150],[s*140,170],[s*140,-160]],1);c.fill();
    c.globalAlpha=.55;path(c,[[-110,-160],[110,-160],[104,-44],[40+fx,-34],[fx,-46],[-40+fx,-34],[-104,-44]],1);c.fill(); // เงาผม
    if(S.gaunt||S.old){c.globalAlpha=.5;for(const q of[-1,1]){path(c,[[q*80+fx*.3,34],[q*50+fx*.6,58],[q*44+fx*.5,92],[q*70,98]],1);c.fill()}}
    if(S.gaunt||S.old){const r=RNG(4);c.fillStyle='#2a2427';for(let i=0;i<(S.gaunt?300:140);i++){const a=r()*PI,rr=.72+r()*.4;const x=Math.cos(a)*78*rr+t*8,y=62+Math.sin(a)*86*rr;c.globalAlpha=.18+r()*.24;c.fillRect(x,y,2,3)}}
    c.globalAlpha=.16;c.fillStyle='#c0504a';for(const q of[-1,1]){c.beginPath();c.ellipse(q*46+fx,44+fy,22,10,0,0,7);c.fill()}c.globalAlpha=1});
  c.save();c.translate(fx,fy);const ex=S===SPEC.meen?43:42;
  for(const s of[-1,1]){const far=s*t>.25;eye(c,S,s*ex*(far?.92:1),far,st);
    const b=st.brow||0,wr=st.worry||0;tap(c,[[s*18,-34+b*6-wr*9],[s*42,-41+b*1.5-wr*2],[s*(far?64:70),-31-b*2+wr*4]],S.brow*(1),S.brow*.35,S.browc);
    if(S.old||S.gaunt){ln(c,[[s*24,19],[s*44,25],[s*62,18]],2,S.sh);if(S.old){ln(c,[[s*30,58],[s*40,78],[s*40,98]],2.6,S.sh);ln(c,[[s*68,-6],[s*82,-12]],2,S.sh);ln(c,[[s*68,4],[s*82,6]],2,S.sh)}}}
  if(S.old||(S.gaunt&&(st.worry||0)>.7)){ln(c,[[-30,-66],[0,-70],[30,-66]],2,S.sh)}if((st.brow||0)>.4||(st.worry||0)>.5){ln(c,[[-5,-38],[-3,-26]],2.2,S.sh);ln(c,[[6,-38],[4,-26]],2.2,S.sh)}
  // จมูก
  ln(c,[[t*7+3,22],[t*12+7,46],[t*12+3,54]],2.6,S.sh);path(c,[[t*12-11,57],[t*12,63],[t*12+12,57],[t*12+4,53]],1);c.fillStyle=S.sh;c.fill();ln(c,[[t*12-6,58],[t*12-2,60]],2.2,'#5b332a');ln(c,[[t*12+4,60],[t*12+8,58]],2.2,'#5b332a');
  mouth(c,S,t*7,95,{m:st.m||0,smile:st.smile,sad:st.sad,round:st.round});
  if(who=='chai'){path(c,[[t*9-32,86],[t*9-14,76],[t*9,79],[t*9+14,76],[t*9+32,86],[t*9+14,84],[t*9,86],[t*9-14,84]],1);c.fillStyle='#33343a';c.fill()}
  c.restore();
  if(who=='meen')hairMeen(c,S,t,st);else if(who=='chai')hairChai(c,S,t);else hairInj(c,S,t,st);
  if(st.wet){c.strokeStyle='rgba(225,240,250,.75)';c.lineWidth=2.4;const r=RNG(8);for(let i=0;i<9;i++){const x=-70+r()*140,y=-20+((r()*150+(st.T||0)*26)%160);if(Math.abs(x)<74-(y>70?(y-70)*.6:0)&&!(Math.abs(x)<40&&y>62)&&!(y<26&&Math.abs(x)>10)){c.beginPath();c.moveTo(x,y);c.lineTo(x+.5,y+7);c.stroke()}}}
  c.restore()}
function strands(c,L,col,w=2.4){for(const p of L)tap(c,p,w,.6,col)}
function hairMeen(c,S,t,st){const x=t*14,sw=(st.sway||0);
  // หมวกผม + หน้าม้าปัดข้าง
  const cap=[[-96,28],[-104,-40],[-97,-104],[-58,-146],[2,-159],[60,-145],[98,-103],[104,-40],[96,28],[90,-6,1],[84,-54],[62+x,-86],[26+x,-100,1],[8+x,-72],[-26+x,-46],[-62+x*.5,-34],[-84,-30],[-90,-4,1]];
  shp(c,cap,S.hair,4);
  clipIn(c,cap,()=>{c.globalAlpha=.7;for(let i=0;i<9;i++)tap(c,[[26+x-i*3,-106],[-10+x-i*9,-92+i*4],[-60+x*.5-i*4,-62+i*5]],3,1,S.hl);for(let i=0;i<7;i++)tap(c,[[30+x+i*4,-108],[62+x*.6+i*5,-96+i*4],[88+i*2,-50+i*8]],3,1,S.hl);c.globalAlpha=.9;tap(c,[[-78,-110],[-34,-133],[20,-139],[68,-122]],3,14,'rgba(120,150,185,.33)');c.globalAlpha=1});
  strands(c,[[[-70+x*.6,-40],[-86,6],[-84+sw,58],[-94+sw,92]],[[-80,-30],[-98,20],[-98+sw,76]],[[82,-40],[95,10],[88+sw,60],[97+sw*1.3,104]],[[90,-30],[104,26],[102+sw,70]],[[20+x,-100],[4+x,-60],[-8+x+sw*.4,-22]],[[34+x,-100],[46+x,-66],[52+x+sw*.3,-34]]],S.hair,8)}
function hairChai(c,S,t){const cap=[[-98,10],[-104,-44],[-96,-108],[-60,-146],[0,-160],[60,-146],[96,-108],[104,-44],[98,10],[92,-16,1],[86,-66,1],[60+t*8,-96],[20+t*8,-104],[-24+t*8,-100],[-62+t*8,-92],[-86,-66,1],[-92,-16,1]];shp(c,cap,S.hair,4);clipIn(c,cap,()=>{const r=RNG(3);for(let i=0;i<70;i++){const x=-96+r()*192,y=-150+r()*60,k=Math.abs(x)>66;tap(c,[[x,y],[x+(x>0?6:-6),y+16+r()*14]],3,.6,k?'#a3a9b2':(r()<.25?'#7d848e':'#3a3d45'))}for(const s of[-1,1])for(let i=0;i<14;i++)tap(c,[[s*(88+r()*14),-60+r()*50],[s*(90+r()*12),-40+r()*50]],3,.8,'#9aa1ab')})}
function hairInj(c,S,t,st){const x=t*10;const cap=[[-92,-2],[-102,-54],[-96,-116],[-58,-158],[2,-170],[58,-156],[96,-114],[102,-54],[92,-2],[86,-34,1],[74,-62],[64+x,-28,1],[50+x,-74],[34+x,-36,1],[14+x,-80],[-6+x,-26,1],[-26+x,-76],[-46+x,-34,1],[-58+x,-70],[-76,-26,1],[-84,-50]];shp(c,cap,S.hair,4);clipIn(c,cap,()=>{for(let i=0;i<16;i++){const a=-88+i*12;tap(c,[[a*.4,-164],[a*.9,-120],[a+4,-60]],3,1,S.hl)}});strands(c,[[[-56+x,-60],[-50+x,-20],[-54+x,14]],[[30+x,-60],[38+x,-18],[34+x,6]],[[80,-40],[92,0],[86,34]]],S.hair,7)}
// ---------- ครึ่งตัว ----------
function neck(c,S,w=32){shp(c,[[-w,90],[-w-2,170],[-w-22,214],[w+22,214],[w+2,170],[w,90]],S.skin,4);path(c,[[-w,96],[w,96],[w+2,160],[0,186],[-w-2,150]],1);c.fillStyle=S.sh;c.fill()}
function bustMeen(c,st={}){const S=SPEC.meen,J='#8f2f33',Js='#5d1d25',br=(st.br||0);
  // หางม้าต่ำหลังคอ
  shp(c,[[-30,60],[-66,130],[-74,220],[-52,300],[-30,330,1],[-22,240],[10,150],[30,60]].map(([x,y])=>[x-(st.turn||0)*26+(st.pony||0)+(y>150?(st.sway||0):0),y]),S.hair,4);
  neck(c,S,30);c.save();c.translate(0,br);
  const body=[[-46,190],[-120,214],[-186,250],[-226,330],[-250,470],[-262,700],[262,700],[250,470],[226,330],[186,250],[120,214],[46,190],[0,236]];shp(c,body,J,4.6);
  clipIn(c,body,()=>{c.fillStyle=Js;const s=st.side??1;path(c,[[s*70,180],[s*96,300],[s*76,420],[s*104,560],[s*92,720],[s*300,720],[s*300,180]],1);c.fill();
    path(c,[[-160,330],[-150,470],[-176,720],[-196,720],[-176,470]],1);c.fill();path(c,[[-60,430],[-20,520],[-50,640],[-34,500]],1);c.fill();
    c.fillStyle='#b9bdb8';c.fillRect(-300,452,600,30);c.fillStyle='#7f8a8c';c.fillRect(-300,474,600,8);c.fillStyle=INK;c.fillRect(-300,449,600,3.5);c.fillRect(-300,482,600,3.5)});
  // ปก
  shp(c,[[-44,176],[-86,206],[-70,276],[-6,250,1],[-10,226]],J,4);shp(c,[[44,176],[86,206],[70,276],[6,250,1],[10,226]],Js,4);shp(c,[[-24,204],[0,244],[24,204],[0,216]],'#20242c',3);
  ln(c,[[0,250],[2,420],[0,700]],4);ln(c,[[10,262],[11,700]],2,'#3d1118');
  // สายกระเป๋า: ไหล่ขวาเธอ (ซ้ายภาพ) ไปสะโพกซ้าย
  c.save();path(c,body,1);c.clip();c.lineWidth=30;c.strokeStyle=INK;c.beginPath();c.moveTo(-150,200);c.lineTo(220,640);c.stroke();c.lineWidth=23;c.strokeStyle='#252a33';c.stroke();c.lineWidth=3;c.strokeStyle='#4a5362';c.beginPath();c.moveTo(-143,198);c.lineTo(228,638);c.stroke();c.restore();
  if(st.radio!==0){radio(c,122,330,.62,st.led)}c.restore()}
function radio(c,x,y,s,led=1){c.save();c.translate(x,y);c.scale(s,s);shp(c,[[-26,-150,1],[-26,-50,1],[-6,-50,1],[-10,-150,1]],'#15181e',4);shp(c,[[-44,-52,1],[44,-52,1],[48,110,1],[-48,110,1]],'#2b3039',5);c.fillStyle='#1a1e25';c.fillRect(-34,-10,68,54);c.fillStyle='#454d5a';for(let i=0;i<5;i++)c.fillRect(-28,56+i*9,56,4);shp(c,[[14,-70,1],[36,-70,1],[36,-50,1],[14,-50,1]],'#3a404b',4);c.fillStyle=led?'#7de08a':'#223';c.beginPath();c.arc(-24,-32,7,0,7);c.fill();if(led)glow(c,-24,-32,46,'rgba(90,230,120,0.7)');c.restore()}
function bustChai(c,st={}){const S=SPEC.chai;neck(c,S,42);const body=[[-56,186],[-140,216],[-216,262],[-258,360],[-278,520],[-284,720],[284,720],[278,520],[258,360],[216,262],[140,216],[56,186],[0,240]];shp(c,body,'#24304a',4.6);clipIn(c,body,()=>{c.fillStyle='#172033';const s=st.side??1;path(c,[[s*90,180],[s*120,360],[s*100,720],[s*320,720],[s*320,180]],1);c.fill()});
  shp(c,[[-136,214],[-66,232],[-40,420],[-34,720],[-196,720],[-190,420],[-176,240]],'#8a3034',4);shp(c,[[136,214],[66,232],[40,420],[34,720],[196,720],[190,420],[176,240]],'#5f1f27',4);c.fillStyle='#b9bdb8';c.fillRect(-190,470,152,26);c.fillStyle='#7f8a8c';c.fillRect(38,470,152,26);
  shp(c,[[-54,178],[-96,206],[-74,262],[-4,240,1]],'#2c3a58',4);shp(c,[[54,178],[96,206],[74,262],[4,240,1]],'#1d2840',4)}
function bustInj(c,st={}){const S=SPEC.inj;neck(c,S,30);const A='#a7967b',B='#6f6353',body=[[-44,190],[-112,216],[-176,254],[-206,340],[-226,500],[-232,720],[232,720],[226,500],[206,340],[176,254],[112,216],[44,190],[0,250]];shp(c,body,A,4.6);clipIn(c,body,()=>{c.fillStyle=B;const s=st.side??1;path(c,[[s*60,180],[s*88,320],[s*70,470],[s*96,720],[s*300,720],[s*300,180]],1);c.fill();for(const f of[[[-120,260],[-96,360],[-130,500],[-110,350]],[[-40,300],[-26,430],[-60,620],[-44,420]],[[-170,300],[-150,460],[-180,650],[-168,460]]]){path(c,f,1);c.fill()}});shp(c,[[-42,180],[-80,204],[-52,266],[0,250,1],[-14,222]],A,4);shp(c,[[42,180],[80,204],[52,266],[0,250,1],[14,222]],B,4);ln(c,[[0,252],[3,450],[0,720]],3.4);c.fillStyle='#4a4236';for(const y of[300,390,480,570]){c.beginPath();c.arc(12,y,6,0,7);c.fill()}}
function bust(c,who,x,y,s,st={}){c.save();c.translate(x,y);c.scale(s*(st.flip?-1:1),s);({meen:bustMeen,chai:bustChai,inj:bustInj})[who](c,st);c.translate(0,(st.br||0)*.6);head(c,who,st);c.restore()}
// ฝูงชน
function extra(c,x,y,s,o){const r=RNG(o.seed),S={skin:['#dcae88','#cf9c75','#e6bd9a'][o.seed%3],sh:'#96684f',jaw:SPEC[o.f?'meen':'chai'].jaw.map(([a,b])=>[a*(.92+r()*.1),b]),eye:o.f?[42,20]:[36,15],iris:'#2a1a12',brow:o.f?6:9,browc:'#1c1b20',hair:o.f?'#1a171c':'#17181c',hl:'#3b4352',lip:'#9a5a4e'};
  c.save();c.translate(x,y);c.scale(s,s);if(o.f)shp(c,[[-108,-40],[-120,80],[-112,230],[112,230],[120,80],[108,-40]],S.hair,4);neck(c,S,o.f?28:40);const col=o.col,b=[[-46,190],[-130,218],[-200,262],[-236,380],[-250,720],[250,720],[236,380],[200,262],[130,218],[46,190],[0,238]];shp(c,b,col,4.6);clipIn(c,b,()=>{c.fillStyle='rgba(10,14,26,.4)';path(c,[[60,180],[90,360],[70,720],[320,720],[320,180]],1);c.fill()});
  SPEC._x=S;head(c,'_x',{turn:o.turn,pitch:o.pitch,look:[.5,-.9],open:1.05,worry:.5,m:o.m,T:0,tilt:o.tilt});c.restore()}
const _hi=hairInj;hairInj=function(c,S,t,st){if(S===SPEC._x&&S.eye[0]>40)return hairMeen(c,S,t,st);return S===SPEC._x?hairChai0(c,S,t):_hi(c,S,t,st)};
function hairChai0(c,S,t){shp(c,[[-96,0],[-104,-50],[-94,-116],[-54,-158],[4,-170],[62,-154],[98,-110],[104,-50],[96,0],[90,-30,1],[78,-74,1],[40+t*10,-60,1],[14+t*10,-88],[-20+t*10,-58,1],[-50,-84],[-82,-46,1],[-90,-26,1]],S.hair,4);strands(c,[[[-60,-140],[-10,-150],[50,-134]]],S.hl,8)}
// คนวิ่งด้านข้าง (เงา) หันซ้าย
function runner(c,x,y,s,ph,col,o={}){c.save();c.translate(x,y+Math.abs(Math.sin(ph))*-14*s);c.scale(s,s);const leg=(p,k)=>{const a=Math.sin(p)*.95,b=Math.max(0,Math.cos(p))*1.5+.18,hx=0,hy=-190,kx=hx-Math.sin(a)*98,ky=hy+Math.cos(a)*98,q=a-b,fx=kx-Math.sin(q)*98,fy=ky+Math.cos(q)*98;tap(c,[[hx,hy],[kx,ky]],48,34,k);tap(c,[[kx,ky],[fx,fy]],34,20,k);tap(c,[[fx+6,fy],[fx-34,fy+6]],20,14,k)},arm=(p,k)=>{const a=Math.sin(p)*.9,ex=-26-Math.sin(a)*66,ey=-330+Math.cos(a)*66,q=a+1.45;tap(c,[[-26,-330],[ex,ey]],30,24,k);tap(c,[[ex,ey],[ex-Math.sin(q)*62,ey+Math.cos(q)*62]],24,14,k)};
  const dk=o.dk||'#0a0f18';arm(ph+PI,dk);leg(ph+PI,dk);shp(c,[[-6,-196],[-58,-330],[-44,-364],[2,-364],[28,-320],[30,-190]],col,0);leg(ph,col);arm(ph,col);c.fillStyle=col;c.beginPath();c.ellipse(-46,-404,30,36,-.2,0,7);c.fill();c.fillRect(-46,-378,24,24);if(o.long){tap(c,[[-34,-430],[10,-410],[46+Math.sin(ph)*10,-380]],40,6,col)}c.restore()}
// มีนยืนเต็มตัวขนาดเล็ก (3/4 หลัง/ข้าง)
function meenSmall(c,x,y,s,o={}){c.save();c.translate(x,y);c.scale(s*(o.flip?-1:1),s);const J='#8f2f33',w=o.walk||0,a=Math.sin(w)*.32;for(const k of[-1,1]){const q=a*k;limb(c,[[k*12,-200],[k*12+Math.sin(q)*90,-104],[k*12+Math.sin(q)*150-Math.max(0,-q)*40,-8]],44,24,'#4a515e');tap(c,[[k*12+Math.sin(q)*150-Math.max(0,-q)*40-10,-8],[k*12+Math.sin(q)*150-Math.max(0,-q)*40+30,-4]],24,18,'#0f1218')}
  limb(c,[[-40,-360],[-56,-290],[-44,-216]],28,20,'#5d1d25');shp(c,[[-46,-372],[-54,-280],[-46,-190],[46,-190],[52,-280],[42,-372],[0,-386]],J,3);c.fillStyle='#aeb3af';c.fillRect(-50,-262,100,13);limb(c,[[34,-356],[58,-300],[92,-262]],28,18,J);
  c.fillStyle='#15161d';c.beginPath();c.ellipse(0,-424,34,41,0,0,7);c.fill();tap(c,[[-14,-420],[-34,-380],[-34,-330]],24,5,'#15161d');c.fillStyle='#e3b792';c.beginPath();c.ellipse(16,-416,18,26,0,0,7);c.fill();c.fillStyle='#15161d';c.beginPath();c.ellipse(6,-440,32,24,.2,0,7);c.fill();tap(c,[[84,-266],[128,-262]],16,20,'#333b47');c.restore();return[x+(o.flip?-1:1)*128*s,y-262*s]}
