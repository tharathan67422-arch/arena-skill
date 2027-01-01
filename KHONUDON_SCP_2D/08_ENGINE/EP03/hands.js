// ================= มือแบบเรียบ แยกตามตัวละคร =================
// ข้อมืออยู่ (0,0) นิ้วชี้ไป +x นิ้วโป้งอยู่ด้าน -y · pose: open reach fist point
const HANDS={
 kon:{n:'คนอุดร',d:'มือใหญ่ นิ้วสั้นหนา พันผ้านักมวย',sk:'#cf966c',sh:'#93603f',w:30,L:.86,pw:1.16,wrap:1,sleeve:'#26375a'},
 meen:{n:'มีน',d:'มือเรียวเล็ก ถุงมือแพทย์สีฟ้า',sk:'#e3b792',sh:'#ab7a5c',gl:'#62b6cf',gs:'#2f7f9b',w:21,L:.95,pw:.86,cuff:'roll',sleeve:'#8f2f33'},
 phop:{n:'ภพ',d:'มือผอม นิ้วยาว มือเปล่า ใส่นาฬิกาดำ',sk:'#dcab84',sh:'#a06f55',w:20,L:1.12,pw:.86,watch:1,sleeve:'#6e7680'},
 dech:{n:'เดช',d:'มือหนา ถุงมือดำเปิดปลายนิ้ว',sk:'#bd8660',sh:'#80553a',gl:'#2c3138',gs:'#14171c',half:1,w:29,L:.96,pw:1.18,cuff:'strap',sleeve:'#46523a'},
 yai:{n:'ยาย',d:'มือเล็กผอม ผูกสายสิญจน์',sk:'#b98a68',sh:'#7f563f',w:17,L:.9,pw:.78,knob:1,thread:1,sleeve:'#8a5b7a'},
 doc:{n:'หมอกาฬโรค',d:'ถุงมือหนังดำ นิ้วยาวแหลม ด้ายแดง',sk:'#3a4152',sh:'#12151c',gl:'#454d61',gs:'#171a23',w:22,L:1.42,pw:.92,tip:.35,point:1,stitch:1,cuff:'long',sleeve:'#171a22',ink:'#030406'},
 s02:{n:'คนกางมุ้ง',d:'กระดูกเทาเขียว นิ้วยาวผิดคน เล็บดำ',sk:'#a3aa90',sh:'#5d6550',w:14,L:1.85,pw:.72,tip:.55,knob:1.5,claw:1},
 s01:{n:'เสียงใต้รถ',d:'มือซีดเปียก ข้อนิ้วโปน ยาวเกินคน',sk:'#8d9aa6',sh:'#46525f',w:19,L:1.62,pw:1.02,knob:.6,wet:1},
};
function hand(c,x,y,s,rot,who,o={}){const S=HANDS[who],ps=o.pose||'open',ik=S.ink||INK,g=S.gl,A=g||S.sk,B=g?S.gs:S.sh,w=S.w,pw=S.pw;c.save();c.translate(x,y);c.rotate(rot);c.scale(s,o.flip?-s:s);c.lineCap='round';c.lineJoin='round';
 const N=S.six?5:4,F=[];for(let i=0;i<N;i++){const u=N==4?i/3:i/4,by=mix(-37,37,u)*pw,bx=88-Math.abs(u-.36)*20,l=[92,106,98,76,64][i]*S.L*(N==5&&i==3?1.1:1);let a=mix(-.26,.28,u)*(o.spread??1),b=a*.6,L1=l*.5,L2=l*.5;
  if(ps=='reach'){a*=1.15;b=a+(u-.4)*.5+.34;L1=l*.5;L2=l*.42}if(ps=='point'&&i){L1=0}const p=[[bx-16,by*.94],[bx+Math.cos(a)*L1,by+Math.sin(a)*L1]];p.push([p[1][0]+Math.cos(b)*L2,p[1][1]+Math.sin(b)*L2]);F.push({p,i,by,fold:ps=='fist'||(ps=='point'&&i>0)})}
 const th=ps=='open'?[[18,-22*pw],[52,-62*pw],[82*S.L**.5,-88*pw]]:ps=='reach'?[[18,-22*pw],[62,-60*pw],[100*S.L**.5,-62*pw]]:[[20,-26*pw],[58,-44*pw],[88,-14*pw]];
 const palm=[[-14,-27*pw],[24,-37*pw],[78,-46*pw],[100,-30*pw],[104,8],[94,38*pw],[60,45*pw],[20,37*pw],[-14,27*pw]],arm=[[-(o.len??420),-44*pw],[-150,-38*pw],[-20,-26*pw],[-4,-26*pw],[-4,26*pw],[-20,26*pw],[-150,42*pw],[-(o.len??420),50*pw]];
 const seg=(a,b,W,col)=>{c.lineWidth=W;c.strokeStyle=col;c.beginPath();c.moveTo(...a);c.lineTo(...b);c.stroke()},sm=(P,W0,W1,col)=>{seg(P[0],P[1],W0,col);seg(P[1],P[2],W1,col)},up=(P,k)=>P.map(([X,Y])=>[X,Y-k]);
 const lw=o.lw||5,W0=w*1.06,W1=w*(1-(S.tip||.06)*.7);
 const fin=(P,k=1)=>{const a=W0*k,b=W1*k;return{ink(){sm(P,a+lw*2,b+lw*2,ik);if(S.tip)seg(P[2],[P[2][0]*1.04-P[1][0]*.04,P[2][1]],b*.7+lw*2,ik)},fill(){const h=S.half;sm(P,a,b,B);sm(up(P,w*.17),a*.6,b*.58,A);if(h){const m=[mix(P[0][0],P[1][0],.72),mix(P[0][1],P[1][1],.72)],e=Math.atan2(P[1][1]-P[0][1],P[1][0]-P[0][0]);c.lineCap='butt';seg(m,P[1],a,S.sh);c.lineCap='round';seg(P[1],P[2],b,S.sh);c.lineCap='butt';seg([m[0],m[1]-w*.17],[P[1][0],P[1][1]-w*.17],a*.58,S.sk);c.lineCap='round';seg([P[1][0],P[1][1]-w*.17],[P[2][0],P[2][1]-w*.17],b*.58,S.sk);c.lineCap='butt';seg([m[0]-3*Math.cos(e),m[1]-3*Math.sin(e)],[m[0]+3*Math.cos(e),m[1]+3*Math.sin(e)],a+3,ik);c.lineCap='round'}
  if(S.knob){for(const q of[P[1]]){c.fillStyle=B;c.beginPath();c.arc(q[0],q[1],w*(.5+.1*S.knob),0,7);c.fill();c.fillStyle=A;c.beginPath();c.arc(q[0],q[1]-w*.12,w*(.32+.1*S.knob),0,7);c.fill()}}
  if(S.claw||S.point){const e=P[2],d=P[1],k=Math.atan2(e[1]-d[1],e[0]-d[0]);c.save();c.translate(...e);c.rotate(k);if(S.point){c.beginPath();c.moveTo(-2,-W1*.5-lw*.6);c.lineTo(34,1);c.lineTo(-2,W1*.5+lw*.6);c.fillStyle=ik;c.fill();c.fillStyle=A;c.beginPath();c.moveTo(-3,-W1*.44);c.lineTo(23,0);c.lineTo(-3,W1*.1);c.fill()}else{c.fillStyle='#15140f';c.beginPath();c.moveTo(-4,-W1*.5);c.quadraticCurveTo(16,-W1*.5,30,2);c.quadraticCurveTo(12,W1*.6,-4,W1*.5);c.fill()}c.restore()}}}};
 shp(c,arm,g&&S.cuff!='long'?S.sk:A,lw);clipIn(c,arm,()=>{c.fillStyle=g&&S.cuff!='long'?S.sh:B;path(c,[[-460,12],[-150,10],[0,6],[0,70],[-460,80]],1);c.fill()});
 const op=F.filter(f=>!f.fold).map(f=>fin(f.p)),T=fin(th,1.12);const thF=ps=='fist'||ps=='point';op.forEach(f=>f.ink());if(!thF)T.ink();shp(c,palm,null,lw*2,ik);op.forEach(f=>f.fill());if(!thF)T.fill();
 path(c,palm,1);c.fillStyle=B;c.fill();clipIn(c,palm,()=>{c.fillStyle=A;path(c,[[-20,-40*pw],[30,-52*pw],[110,-52*pw],[112,2],[84,20*pw],[30,14*pw],[-20,8*pw]],1);c.fill()});
 for(let i=0;i<F.length-1;i++)if(!F[i].fold||!F[i+1].fold){const a=(F[i].by+F[i+1].by)/2;ln(c,[[92,a],[102,a*1.03]],lw*.9,ik)}
 if(thF){for(const f of F.filter(f=>f.fold)){const P=[[82,f.by*.95],[106,f.by*.95]];seg(P[0],P[1],w*1.12+lw*2,ik)}for(const f of F.filter(f=>f.fold)){const P=[[82,f.by*.95],[106,f.by*.95]],t=S.half?S.sk:A,u=S.half?S.sh:B;seg(P[0],P[1],w*1.12,u);seg(up(P,w*.17)[0],up(P,w*.17)[1],w*.68,t);if(S.half){c.lineCap='butt';seg([70,P[0][1]],[88,P[0][1]],w*1.12,B);seg([86,P[0][1]],[91,P[0][1]],w*1.12+2,ik);c.lineCap='round'}}}
 if(S.stitch){for(let i=0;i<4;i++){ln(c,[[14+i*17,-10],[22+i*17,4]],3.6,'#c4262a')}ln(c,[[10,-3],[78,-3]],2,'#6d1216')}
 if(S.wet){c.fillStyle='rgba(235,248,255,.75)';for(const[X,Y,r]of[[30,-18,5],[62,-26,7],[-60,-14,6],[-110,-20,5]]){c.beginPath();c.ellipse(X,Y,r*1.7,r*.7,-.2,0,7);c.fill()}}
 const band=(X,W,col,sh)=>{const p=[[X,-31*pw,1],[X+W,-29*pw,1],[X+W+3,0],[X+W,29*pw,1],[X,31*pw,1],[X-3,0]];shp(c,p,col,lw);clipIn(c,p,()=>{c.fillStyle=sh;c.fillRect(X-9,8,W+20,60)})};
 if(S.wrap){for(let i=0;i<4;i++)band(-62+i*17,18,'#ece4d2','#b7a98f');const p=[[44,-44*pw],[70,-48*pw],[76,0],[66,45*pw],[40,42*pw],[46,0]];shp(c,p,'#ece4d2',lw);clipIn(c,p,()=>{c.fillStyle='#b7a98f';c.fillRect(20,12,80,60)});ln(c,[[58,-44*pw],[62,0],[54,42*pw]],2.4,'#a2937a')}
 if(S.cuff=='roll'){band(-34,34,g,S.gs);band(-42,11,'#8fd3e6',g)}if(S.cuff=='strap'){band(-30,32,g,S.gs);band(-20,13,'#59616c','#363c45')}if(S.cuff=='long')band(-150,16,'#6d1216','#3a080b');
 if(thF){T.ink();T.fill()}
 if(S.watch){band(-46,17,'#1b1e25','#0c0e12');shp(c,[[-54,-17,1],[-22,-17,1],[-22,15,1],[-54,15,1]],'#15171d',lw);c.fillStyle='#8fe3d6';c.fillRect(-48,-11,20,20)}
 if(S.thread){for(const X of[-34,-27,-20])ln(c,[[X,-23],[X+4,0],[X,23]],3.4,'#f3eedf')}
 if(S.sleeve&&o.sleeve!==0){const z=S.cuff=='long'?190:S.wrap?120:96,Lx=(o.len??420)+30,p=[[-Lx,-78*pw,1],[-z,-62*pw,1],[-z+8,0],[-z,64*pw,1],[-Lx,86*pw,1]];shp(c,p,S.sleeve,lw+1);clipIn(c,p,()=>{c.fillStyle='rgba(6,8,18,.42)';c.fillRect(-Lx,12,Lx,120);ln(c,[[-z-20,-70*pw],[-z-13,0],[-z-20,72*pw]],3.4,'rgba(6,8,18,.55)')})}
 c.restore()}
