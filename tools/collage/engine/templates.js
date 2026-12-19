/* Scene templates: complete, directed scenes. You give the pictures, the words and the cue times; layout, motion, camera and sound cues are built in.
   Every template takes {at, board, mood, enter, cam, extra:[items]} besides its own slots, and returns one scene for FILM({scenes:[...]}). See SKILL.md. */
(function(){
const R=FX.rnd, N=(v,d)=>v==null?d:v, need=(o,k,n)=>{for(const x of k)if(o[x]==null)throw new Error('S.'+n+': "'+x+'" is required')};
const mk=(o,def,items,camf)=>{if(o.at==null)throw new Error('a scene template needs at:<start time>');
 const bd=o.board||def.board||'cream';if(bd==='navy'||bd==='ink')for(const d of items)if(d){if(d.lab!=null&&d.style==='blk')d.style='yel';if(d.ink&&(d.color==='ink'||d.color==null))d.color='wht';if(d.dots&&d.color==='ink')d.color='yel'}
 return {at:o.at,board:bd,mood:o.mood||def.mood||'bright',enter:o.enter||def.enter,glow:o.glow||def.glow,punch:def.punch,ground:o.ground,sfx:(def.sfx||[]).concat(o.sfx||[]),cam:o.cam,camf:o.cam?null:camf,items:items.filter(Boolean).concat(o.extra||[])}};
const wrap=(s,fit,size)=>{s=String(s);if(/\n|<br>/.test(s))return s.replace(/\n/g,'<br>');const n=FX.count(s),em=/^[\x00-\x7F]*$/.test(s)?.6:.98;if(n*size*em<=fit*1.08||s.indexOf(' ')<0)return s;
  let best=-1,bd=1e9;for(let i=0;i<s.length;i++)if(s[i]===' '){const d=Math.abs(i-s.length/2);if(d<bd){bd=d;best=i}}return s.slice(0,best)+'<br>'+s.slice(best+1)};
const lab=(text,x,y,o)=>{if(text==null)return null;const d=Object.assign({x,y,size:64,fit:820,r:-2},o);d.lab=wrap(text,d.fit,d.size);return d};
const REG={india:{lon:[66,98],lat:[5,37]},south_asia:{lon:[58,102],lat:[2,39]},tamilnadu:{lon:[75.3,81.2],lat:[7.8,14]},bay:{lon:[72,126],lat:[-11,31]},se_asia:{lon:[90,142],lat:[-12,28]},asia:{lon:[38,150],lat:[-11,56]},
 middle_east:{lon:[24,66],lat:[10,43]},europe:{lon:[-13,46],lat:[34,63]},africa:{lon:[-21,56],lat:[-37,39]},n_america:{lon:[-132,-58],lat:[10,60]},s_america:{lon:[-86,-30],lat:[-57,15]},
 indian_ocean:{lon:[28,125],lat:[-40,32]},world:{lon:[-170,180],lat:[-57,76]},australia:{lon:[108,160],lat:[-46,-8]},east_asia:{lon:[95,148],lat:[18,54]}};
const S={};

/* 1. HOOK  hero + a statement + the surprising object flying in */
S.hook=o=>{need(o,['hero','say'],'hook');const t=o.at,sa=N(o.sayAt,t+.45),ob=N(o.objectAt,sa+.7),su=N(o.subAt,ob+.9);
 return mk(o,{board:'navy',mood:'tense',glow:[620,600]},[
  {dots:330,color:'yel',op:.3,x:520,y:610},
  {spr:o.hero,w:N(o.heroW,400),x:520,y:610,r:-4,in:['from',t+.02,.4],from:[-420,640,-14],bounce:[sa,.45,12],wob:1},
  lab(o.say,1290,250,{size:84,fit:1000,r:-3,in:['slap',sa]}),
  o.object&&{spr:o.object,w:N(o.objectW,380),x:1310,y:600,r:5,in:['from',ob],from:[2400,420,40],bounce:[ob+.3,.5,12]},
  lab(o.sub,1290,925,{style:'wht',size:62,fit:900,r:2,in:['from',su,.3],from:[1290,1320,8]}),
  ...(o.q===false?[]:[[240,250,-14],[900,470,12],[230,900,-8]].map(([x,y,r],i)=>({txt:'?',font:'fat',size:150,color:'red',x,y,r,in:['pop',N(o.qAt,Math.min(su+.15,Math.max(ob+.9,(ob+su)/2)))+i*.16,.25],wob:1.5,over:true})))],
  (a,b)=>[[a,900,550,1.12],[ob,960,545,1.02],[b,1010,550,1.1]])};

/* 2. TWIST  one-beat red interruption */
S.twist=o=>{need(o,['text'],'twist');const t=o.at;return mk(o,{board:'red',mood:'none',punch:true,sfx:[[t,'scratch'],[t+.2,'boom']]},[
  {rays:true,color:'#B92F1D'},{spr:o.hero||'man_shock',w:330,x:430,y:590,r:-5,in:['pop',t+.1]},
  {txt:o.text,font:'serif',size:150,fit:1050,color:'#FFF6E8',shadow:'ink',x:1150,y:540,r:-3,in:['slap',t+.16],wob:0}])};

/* 3. TITLE  the key term as ransom-note letters */
S.title=o=>{need(o,['word'],'title');const t=o.at,n=FX.count(o.word),lat=/^[\x00-\x7F]*$/.test(o.word),step=lat?Math.min(120,1500/n):Math.min(150,1660/n),size=lat?Math.min(150,step*1.4):Math.min(128,step*.62),wa=N(o.wordAt,t+.2);
 return mk(o,{board:'yel',mood:'bright'},[
  {paper:[Math.min(1800,n*step+200),lat?300:size*2.6+70],color:'ink',x:960,y:455,r:-2,in:['from',t+.02,Math.max(.3,Math.min(.9,wa-t-.12))],from:[-1500,455,-8]},
  lab(o.pre,960,215,{style:'wht',size:56,fit:900,r:-3,in:['pop',N(o.preAt,t+.12)]}),
  ...FX.word(o.word,{x:960-(n-1)*step/2,y:450,step,size,t0:wa}),
  lab(o.sub,960,760,{style:'wht',size:66,fit:1300,r:2,in:['pop',N(o.subAt,wa+n*.075+.4)]})],
  (a,b)=>[[a,960,520,1.14],[b,960,540,1]])};

/* 4. MAP  real coastline; places pinned on their words; routes drawn while a ship / plane / army travels them */
S.map=o=>{need(o,['region'],'map');const t=o.at,rg=typeof o.region==='string'?REG[o.region]:o.region;if(!rg)throw new Error('S.map: unknown region "'+o.region+'" - use one of '+Object.keys(REG).join(' ')+' or {lon:[w,e],lat:[s,n]}');
 const mc=v=>Math.log(Math.tan(Math.PI/4+v*Math.PI/360)),im=v=>(2*Math.atan(Math.exp(v))-Math.PI/2)*180/Math.PI,D=Math.PI/180;
 const k=Math.min(1640/((rg.lon[1]-rg.lon[0])*D),880/(mc(rg.lat[1])-mc(rg.lat[0]))),lc=(rg.lon[0]+rg.lon[1])/2,mC=(mc(rg.lat[0])+mc(rg.lat[1]))/2;
 const lo=[Math.max(-180,lc-1300/k/D),Math.min(180,lc+1300/k/D)],la=[Math.max(-80,im(mC-760/k)),Math.min(84,im(mC+760/k))],w=k*(lo[1]-lo[0])*D,mx0=960+k*((lo[0]+lo[1])/2-lc)*D,my0=560-k*((mc(la[0])+mc(la[1]))/2-mC);
 const g=GEO({lon:lo,lat:la,w,x:mx0,y:my0});
 const items=[{map:{lon:lo,lat:la},w,x:mx0,y:my0,r:-.4,sea:o.sea,land:o.land,in:['rise',t+.02],riseBy:1200,wob:0,bleed:true}],P={},boxes=[],cam=[];
 const hit=(b)=>boxes.some(q=>b[0]<q[2]&&b[2]>q[0]&&b[1]<q[3]&&b[3]>q[1]);
 const vw=r=>r.by===false?0:N(r.byW,/^(wo)?man/.test(r.by||'')?120:170),gap={};for(const r of o.routes||[])for(const e of [r.from,r.to])if(typeof e==='string')gap[e]=Math.max(gap[e]||0,vw(r)/2+14);
 for(const p of o.places||[]){const [x,y]=g(p.lon,p.lat),ta=N(p.at,t+.6),gp=30+(gap[p.name]||0);P[p.name]=[x,y];const sz=N(p.size,44),lw=Math.min(430,FX.count(p.name)*sz*.78+60),lh=sz*1.6;
  let c=null;for(const [sx,sy] of (p.side==='left'?[[-1,0],[1,0]]:[[1,0],[-1,0]]).concat([[1,-1],[-1,-1],[1,1],[-1,1],[0,-1.4],[0,1.4]])){const cx=x+sx*(lw/2+gp),cy=y+sy*(58+(gap[p.name]?40:0)),b=[cx-lw/2,cy-lh/2,cx+lw/2,cy+lh/2];
   if(b[0]<70||b[2]>1850||b[1]<150||b[3]>1020||hit(b))continue;c=[cx,cy,b];break}
  if(!c){const cx=x+(lw/2+gp),cy=y;c=[cx,cy,[cx-lw/2,cy-lh/2,cx+lw/2,cy+lh/2]]}boxes.push(c[2]);
  items.push({txt:'●',size:46,color:p.color||'red',x,y:y-2,in:['pop',ta,.2],bump:[ta+.25],wob:0,over:true,bleed:true});
  if(p.label!==false)items.push({lab:p.name,style:p.style||'wht',size:sz,fit:430,px:20,py:6,pb:2,x:c[0],y:c[1],r:R(x)*4,in:['pop',ta+.08],wob:.3,over:true})}
 let last=null;const RT=o.routes||[];for(let ri=0;ri<RT.length;ri++){const r=RT[ri],nx=RT[ri+1],pv=RT[ri-1],chainN=nx&&nx.from===r.to&&(nx.by||'ship')===(r.by||'ship')&&nx.by!==false,chainP=pv&&pv.to===r.from&&(pv.by||'ship')===(r.by||'ship')&&pv.by!==false;const A=Array.isArray(r.from)?g(r.from[0],r.from[1]):P[r.from],B=Array.isArray(r.to)?g(r.to[0],r.to[1]):P[r.to];if(!A||!B)throw new Error('S.map route: "'+r.from+'" or "'+r.to+'" is not in places');
  const t0=N(r.at,t+1),du=N(r.dur,1.6),dx=B[0]-A[0],dy=B[1]-A[1],d=Math.hypot(dx,dy),k=N(r.curve,.2),mx=(A[0]+B[0])/2-dy/d*d*k*(dx<0?-1:1),my=(A[1]+B[1])/2-Math.abs(dx)/d*d*k,pts=[];
  for(let i=0;i<=24;i++){const u=i/24;pts.push([+((1-u)*(1-u)*A[0]+2*(1-u)*u*mx+u*u*B[0]).toFixed(1),+((1-u)*(1-u)*A[1]+2*(1-u)*u*my+u*u*B[1]).toFixed(1)])}
  items.push({ink:'M'+pts.map(q=>q.join(' ')).join(' L'),color:r.color||'red',w:N(r.w,9),draw:[t0,t0+du],ease:'io',arrow:r.arrow!==false});
  const bw=N(r.byW,/^(wo)?man/.test(r.by||'')?120:170);if(r.by!==false)items.push({spr:r.by||'ship',w:bw,x:A[0],y:A[1],dy:/^(wo)?man/.test(r.by||'')?-bw*.62:-bw*.28,along:pts,travel:[t0,t0+du],face:true,in:chainP?['cut',t0]:['pop',t0-.12,.2],out:chainN?['cut',N(nx.at,t+1)]:r.stay?null:['pop',t0+du+.2],wob:0,over:true});
  if(r.flag)items.push({spr:'flag',w:110,x:B[0]+44,y:B[1]-74,r:6,in:['from',t0+du+.05],from:[B[0]+44,B[1]+260,10],over:true});
  if(o.follow!==false){const z=N(r.zoom,Math.max(1.15,Math.min(2.2,760/Math.max(d,1))));if(!cam.length)cam.push([t,960,560,1]);cam.push([t0-.5,last?last[0]:960,last?last[1]:560,last?last[2]:1],[t0,A[0],A[1],z],[t0+du,B[0],B[1],z]);last=[B[0],B[1],z]}}
 items.push(lab(o.title,440,100,{style:'yel',size:60,fit:700,r:-3,hud:true,in:['slap',N(o.titleAt,t+.35)],over:true}));
 const z=o.zoom;if(z){const q=Array.isArray(z.to)?g(z.to[0],z.to[1]):P[z.to];if(!cam.length)cam.push([t,960,560,1]);cam.push([z.at-.6,last?last[0]:960,last?last[1]:560,last?last[2]:1],[z.at,q[0],q[1],N(z.z,1.8)])}
 cam.sort((a,b)=>a[0]-b[0]);const sc=mk(o,{board:'kraft',mood:'warm'},items,(a,b)=>[[a,960,560,1],[b,960,560,1.08]]);if(cam.length&&!o.cam){sc.cam=cam;sc.camf=null}sc.geo=g;return sc};

/* 5. COUNT  n things dealt into a grid with a running counter; optional flip into what they buy / become; optional loss */
S.count=o=>{need(o,['item','n'],'count');const t=o.at,n=o.n,cols=o.cols||(n<=5?n:Math.ceil(n/2)),rows=Math.ceil(n/cols),dx=Math.min(250,(o.take&&o.take.by?900:1040)/cols),dy=Math.min(250,500/rows),iw=N(o.itemW,Math.min(dx*.9,dy*1.4)),
  gx=o.take&&o.take.by?1150:1270,G=FX.grid(n,cols,gx-(cols-1)*dx/2,470-(rows-1)*dy/2,dx,dy),d0=N(o.dealAt,t+.5),st=N(o.step,Math.min(.14,1.4/n)),c=o.counter||{},fa=o.flipAt,items=[];
 const says=[],bump=[];FX.seq(n,d0+.25,st).forEach((q,i)=>{says.push([q,(c.prefix||'')+(i+1)*(c.each||1)+(c.suffix||'')]);bump.push(q)});
 if(fa!=null&&o.flipCounter)FX.seq(n,fa+.12,st).forEach((q,i)=>{says.push([q,(o.flipCounter.prefix||'')+(i+1)*(o.flipCounter.each||1)+(o.flipCounter.suffix||'')]);bump.push(q)});
 const tk=o.take;if(tk){for(let i=0;i<tk.k;i++){const q=tk.at+i*.18,left=n-i-1,cc=(fa!=null&&o.flipCounter)?o.flipCounter:c;says.push([q+.1,(cc.prefix||'')+left*(cc.each||1)+(cc.suffix||'')]);bump.push(q+.1)}}
 items.push(o.hero&&{spr:o.hero,w:340,x:390,y:610,r:-3,in:['pop',N(o.heroAt,t+.1)]},lab(o.title,gx,140,{style:'wht',size:60,fit:900,in:['pop',N(o.titleAt,t+.2)]}));
 G.forEach(([x,y],i)=>{const gone=tk&&i>=n-tk.k,out=gone?['fly',tk.at+(n-1-i)*.18,.55,1]:null;
  items.push({spr:o.item,w:iw,x,y,r:R(i,3)*9,in:['from',d0+i*st,.3],from:[2250,1250,50],flipOut:fa==null?null:fa+i*st,out:fa==null?out:null});
  if(fa!=null)items.push({spr:o.flipTo,w:N(o.flipW,iw),x,y,r:R(i,5)*14,flipIn:fa+.12+i*st,out})});
 items.push({lab:(c.prefix||'')+(c.each||1)+(c.suffix||''),size:84,fw:780,py:6,pb:0,x:gx,y:885,r:-1.5,in:['pop',d0+.2,.2],says,bump});
 if(tk&&tk.label)items.push(lab(tk.label,430,940,{style:'red',size:56,fit:520,in:['slap',tk.at+.3]}));
 if(tk&&tk.by)items.push({spr:tk.by,w:270,x:1770,y:500,r:6,in:['from',tk.at-.45],from:[2500,500,20]});
 return mk(o,{board:'graph',mood:'bright',enter:'up'},items,(a,b)=>[[a,960,540,1.06],[d0+n*st+.3,960,540,1],[b,1000,545,1.07]])};

/* 6. VERSUS  two sides compared, each with a verdict */
S.versus=o=>{need(o,['left','right'],'versus');const t=o.at,L_=o.left,R_=o.right,la=N(L_.at,t+.4),ra=N(R_.at,la+1.4),items=[lab(o.title,960,120,{style:'blk',size:62,fit:1300,in:['pop',N(o.titleAt,t+.15)]}),
  {ink:'M960 230 L960 960',color:'ink',w:6,op:.25,draw:[t+.1,t+.5]},...FX.word('VS',{x:910,y:520,step:100,size:96,t0:N(o.vsAt,ra-.25)})];
 for(const [d,x,a,dir] of [[L_,480,la,-1],[R_,1440,ra,1]]){const va=N(d.verdictAt,a+1);
  items.push({dots:260,color:d.verdict==='no'?'red':d.verdict==='ok'?'grn':'yel',op:.22,x,y:500,in:['fade',a+.1]},{spr:d.spr,w:N(d.w,360),x,y:500,r:dir*3,in:['from',a],from:[x+dir*1300,500,dir*20],shake:d.verdict==='no'?[va,va+.4,5]:null,bounce:d.verdict==='ok'?[va,.5,12]:null},
   lab(d.label,x,795,{style:d.style||(dir<0?'yel':'wht'),size:60,fit:720,r:dir*2,in:['pop',a+.2]}),
   d.verdict&&{spr:d.verdict==='ok'?'stamp_ok':'stamp_no',w:190,x:x+dir*215,y:300,r:dir*10,flipIn:va,over:true},
   lab(d.note,x,935,{style:d.verdict==='no'?'red':d.verdict==='ok'?'grn':'blk',size:50,fit:780,r:-dir,in:['from',N(d.noteAt,va+.15)],from:[x,1300,dir*8]}))}
 const v=Math.min(N(L_.verdictAt,la+1),N(R_.verdictAt,ra+1));
 return mk(o,{board:'cream',mood:'warm'},items,(a,b)=>[[a,960,540,1.04],[la,960,540,1.04],[la+.5,900,540,1.06],[ra-.2,900,540,1.06],[ra+.4,1020,540,1.06],[Math.max(ra+.9,v),1020,540,1.06],[Math.max(ra+1.5,v+.6),960,540,1],[b,960,540,1.03]])};

/* 7. CHAIN  cause -> effect -> effect, the camera walks along it */
S.chain=o=>{need(o,['steps'],'chain');const t=o.at,st=o.steps,n=st.length,fast=o.fast!=null?o.fast:(N(st[n-1].at,t+.4+(n-1)*1.6)-N(st[0].at,t+.4))<2.8,gap=fast?Math.min(440,1640/n):N(o.gap,700),X=i=>fast?960-(n-1)*gap/2+i*gap:640+i*gap,sw=fast?Math.min(300,gap*.62):340,items=[lab(o.title,fast?960:640,fast?120:130,{style:'blk',size:58,fit:520,in:['pop',N(o.titleAt,t+.15)]})],cam=[];
 st.forEach((s,i)=>{const a=N(s.at,t+.4+i*1.6),x=X(i);
  if(i)items.push({ink:`M${X(i-1)+sw*.66} 500 q${gap/2-sw*.66} -60 ${gap-sw*1.32} 0`,color:s.arrow||'red',w:12,arrow:true,draw:[a-.4,a-.05]});
  items.push({dots:230,color:s.color||['yel','blue','red','grn'][i%4],op:.22,x,y:500,in:['fade',a+.05]},{spr:s.spr,w:N(s.w,sw),x,y:500,r:R(i,2)*8,in:i?['from',a]:['pop',a],from:[x-260,500,-20],bounce:[a+.25,.45,10]},
   lab(s.label,x,fast?740:800,{style:s.style||['yel','wht','red','grn'][i%4],size:fast?48:56,fit:fast?gap*.9:540,r:R(i,4)*5,in:['pop',a+.18]}));
  cam.push([a-.45,i?X(i-1):x,540,.92],[a+.05,x,540,.92])});
 const span=X(st.length-1)-X(0),wa=N(o.wideAt,null);
 if(fast)return mk(o,{board:'graph',mood:'bright'},items,(a,b)=>[[a,X(0)+gap*.3,520,1.12],[N(st[n-1].at,b-1),960,530,1],[b,960,530,1.04]]);
 return mk(o,{board:'graph',mood:'bright'},items,(a,b)=>{const c=[[a,X(0),540,1.1]].concat(cam.slice(1));const z=Math.max(.72,Math.min(1,1900/(span+560)));if(st.length<=4)c.push([wa!=null?wa:Math.max(c[c.length-1][0]+.8,b-1.7),c[c.length-1][1],540,.92],[wa!=null?wa+.7:b-.5,(X(0)+X(st.length-1))/2,540,z]);return c})};

/* 8. TIMELINE  years on a line */
S.timeline=o=>{need(o,['events'],'timeline');const t=o.at,E_=o.events,gap=N(o.gap,680),X=i=>620+i*gap,items=[{ink:`M${X(0)-300} 620 L${X(E_.length-1)+300} 620`,color:'ink',w:10,draw:[t+.1,N(E_[E_.length-1].at,t+3)],ease:'lin'}],cam=[];
 E_.forEach((e,i)=>{const a=N(e.at,t+.4+i*1.5),x=X(i);
  items.push(e.spr&&{spr:e.spr,w:N(e.w,270),x,y:360,r:R(i,6)*8,in:['from',a+.1],from:[x,-300,20]},{lab:String(e.year),style:e.style||'blk',font:'cond',size:92,px:26,py:8,pb:0,css:'letter-spacing:3px;',x,y:620,r:R(i,7)*5,in:['slap',a]},
   lab(e.label,x,790,{style:'wht',size:52,fit:480,r:R(i,8)*4,in:['pop',a+.22]}));cam.push([a-.45,i?X(i-1):x,540,1],[a+.05,x,540,1])});
 const span=X(E_.length-1)-X(0);
 return mk(o,{board:'kraft',mood:'warm'},items,(a,b)=>{const c=[[a,X(0),540,1.1]].concat(cam.slice(1));if(E_.length<=3)c.push([Math.max(c[c.length-1][0]+1,b-1.2),X(E_.length-1),540,1],[b-.4,(X(0)+X(E_.length-1))/2,540,Math.min(1,1700/(span+800))]);return c})};

/* 9. BIGNUM  one number that matters, rolling up */
S.bignum=o=>{need(o,['to'],'bignum');const t=o.at,c0=N(o.countAt,[t+.5,t+1.6]),txt=(o.prefix||'')+'{v}'+(o.suffix||''),hx=o.hero?1260:960;
 return mk(o,{board:'yel',mood:'bright',sfx:o.kaching===false?[]:[[c0[1],'kaching',hx]]},[
  o.hero&&{dots:300,color:'ink',op:.14,x:420,y:610},o.hero&&{spr:o.hero,w:360,x:420,y:610,r:-3,in:['pop',N(o.heroAt,t+.08)],bounce:[c0[1],.5,14]},
  lab(o.label,hx,250,{style:'blk',size:72,fit:1100,in:['pop',N(o.labelAt,t+.2)]}),
  {paper:[Math.min(1080,(String(o.to).length+(o.prefix||'').length+(o.suffix||'').length)*125+140),250],color:'wht',x:hx,y:520,r:-2,in:['from',c0[0]-.3],from:[2600,520,8]},
  {txt,font:o.font||'serif',size:N(o.size,210),fw:1060,fit:1060,color:o.color||'ink',x:hx,y:520,r:-2,count:[c0[0],c0[1],N(o.from,0),o.to,N(o.step,1)],doneColor:o.doneColor||'red',in:['pop',c0[0]-.1,.2],bump:[c0[1]],wob:0,over:true},
  lab(o.sub,hx,830,{style:'red',size:66,fit:1100,r:2,in:['slap',N(o.subAt,c0[1]+.35)]})],
  (a,b)=>o.hero?[[a,940,540,1.02],[c0[0],940,540,1.02],[c0[1],1010,530,1.1],[c0[1]+.7,1010,530,1.1],[Math.min(b,c0[1]+1.4),960,540,1],[b,960,540,1.04]]:[[a,920,540,1.02],[c0[0],920,540,1.02],[c0[1],960,525,1.22],[c0[1]+.7,960,525,1.22],[Math.min(b,c0[1]+1.4),960,540,1],[b,960,540,1.04]])};

/* 10. BARS  paper bars growing from a base line, with rolling values */
S.bars=o=>{need(o,['bars'],'bars');const t=o.at,B=o.bars,n=B.length,mx=o.max||Math.max(...B.map(b=>b.value)),gap=Math.min(330,1200/n),x0=(o.hero?1180:960)-(n-1)*gap/2,items=[
  lab(o.title,960,110,{style:'blk',size:60,fit:1400,in:['pop',N(o.titleAt,t+.15)]}),o.hero&&{spr:o.hero,w:300,x:300,y:660,r:-3,in:['pop',t+.1]},{ink:`M${x0-200} 862 L${x0+(n-1)*gap+200} 862`,color:'ink',w:8,draw:[t+.1,t+.45]}];
 B.forEach((b,i)=>{const a=N(b.at,t+.5+i*.9),h=Math.max(40,560*b.value/mx),x=x0+i*gap,bw=Math.min(210,gap*.66);
  items.push({paper:[bw,h],color:b.color||['blue','red','grn','yel'][i%4],x,y:860-h/2,r:R(i,9)*1.5,grow:[a,a+.6],wob:0},
   {lab:(o.prefix||(/^[₹$€£]$/.test(o.unit||'')?o.unit:''))+'{v}'+(/^[₹$€£]$/.test(o.unit||'')?'':(o.unit||'')),style:'wht',size:54,fw:Math.min(300,gap-20),px:10,py:4,pb:0,x,y:860-h-52,count:[a,a+.6,0,b.value,N(o.step,1)],in:['pop',a+.05,.2],bump:[a+.6],wob:.2,over:true},
   lab(b.label,x,930,{style:'blk',size:44,fit:gap-24,px:16,py:6,pb:2,r:R(i,3)*3,in:['pop',a]}))});
 return mk(o,{board:'graph',mood:'bright'},items,(a,b)=>[[a,960,540,1.05],[b,960,560,1]])};

/* 11. POINTS  2-4 cards: the list, the tips, the reasons */
S.points=o=>{need(o,['points'],'points');const t=o.at,Pn=o.points,n=Pn.length,cw=Math.min(520,(1700-(n-1)*44)/n),x0=960-(n-1)*(cw+44)/2,items=[lab(o.title,960,115,{style:'blk',size:62,fit:1400,in:['pop',N(o.titleAt,t+.15)]})];
 Pn.forEach((p,i)=>{const a=N(p.at,t+.5+i*1.1),x=x0+i*(cw+44);
  items.push({paper:[cw,620],color:p.color||'wht',x,y:610,r:R(i,11)*3,in:['from',a,.4],from:[x+R(i,2)*300,1500,R(i,3)*40]},{txt:String(i+1),font:'fat',size:92,color:'red',x:x-cw/2+62,y:372,r:-8,in:['pop',a+.2],over:true,wob:0},
   p.spr&&{spr:p.spr,w:Math.min(N(p.w,280),cw-110),x,y:560,r:R(i,12)*8,flipIn:a+.3},lab(p.text,x,835,{style:p.style||['yel','blue','red','grn'][i%4],size:52,fit:cw-36,px:18,r:R(i,13)*4,in:['pop',a+.5],over:true}))});
 return mk(o,{board:'kraft',mood:'bright'},items,(a,b)=>[[a,960,540,1.06],[b,960,550,1]])};

/* 12. CROWD  an army / a crowd / a queue moves on a target */
S.crowd=o=>{const t=o.at,who=o.who||'man_soldier',n=N(o.n,6),ma=N(o.marchAt,t+.3),ar=N(o.arriveAt,ma+1.6),T=o.target,cols=Math.ceil(n/2),items=[lab(o.title,620,120,{style:'blk',size:60,fit:900,in:['pop',N(o.titleAt,t+.15)]})];
 const df=o.defeat?N(o.defeat.at,ar+.45):null;
 if(T)items.push({dots:280,color:'red',op:.2,x:1500,y:540,in:['fade',N(T.at,t+.1)+.15],out:df!=null?['fade',df]:null},{spr:T.spr,w:N(T.w,420),id:'tg',x:1500,y:540,r:3,in:['from',N(T.at,t+.1)],from:[2500,300,25],shake:[ar,ar+(df!=null?.4:.6),8],keys:df!=null?[[df,df+.55,{x:2600,y:120,r:60,arc:-160},'i3']]:null,out:df!=null?['cut',df+.55]:null},lab(T.label,1500,845,{style:'wht',size:54,fit:540,in:['pop',N(T.at,t+.1)+.25],out:df!=null?['to',df]:null,to:[2600,845]}));
 for(let i=0;i<n;i++){const row=i%2,c=Math.floor(i/2),x=330+c*Math.min(190,640/cols)+row*60,y=470+row*230;
  items.push({spr:who,w:N(o.whoW,215),x,y,r:R(i,14)*5,in:['from',N(o.enterAt,T&&N(T.at,t+.1)>t+.6?t+.1:ma)+i*.07,.35],from:[-300-i*40,y,0],keys:[[Math.max(ma,N(o.enterAt,T&&N(T.at,t+.1)>t+.6?t+.1:ma)+.5)+i*.04,ar,{x:x+N(o.advance,T?330:520)},'io']],bounce:[ar,.4,10],wob:1})}
 if(o.flag)items.push({spr:'flag',w:170,x:1730,y:320,r:6,in:['from',ar+.15],from:[1730,1300,10],over:true});
 const rs=o.result;if(rs)items.push(lab(rs.text,T?1000:960,955,{style:rs.style||'grn',size:70,fit:900,in:['slap',N(rs.at,ar+.3)]}));
 return mk(o,{board:'mint',mood:'tense',enter:'left'},items,(a,b)=>[[a,930,540,1.03],[ma+.5,930,540,1.03],[ar,1000,540,1.06],[b,1010,545,1.08]])};

/* 13. SAY  a character says it (and another answers) */
S.say=o=>{need(o,['who','text'],'say');const t=o.at,ta=N(o.textAt,t+.4),r=o.reply,ob=o.object,oa=N(o.objectAt,ta+.7),items=[{dots:300,color:'yel',op:.25,x:430,y:640},{spr:o.who,w:420,x:430,y:640,r:-3,in:['pop',t+.06],bounce:[ta,.4,10]},
  lab(o.text,1180,r||ob?270:400,{style:o.style||'wht',size:r||ob?70:84,fit:1020,r:-2,in:['slap',ta]}),{ink:r||ob?'M660 440 q70 -80 170 -110':'M670 500 q80 -60 180 -70',color:'ink',w:8,draw:[ta-.15,ta+.05]}];
 if(ob&&!r)items.push({dots:230,color:'blue',op:.2,x:1290,y:700,in:['fade',oa+.1]},{spr:ob,w:N(o.objectW,380),x:1290,y:700,r:4,in:['from',oa],from:[2400,700,18],bounce:[oa+.35,.4,8]});
 if(r){const ra=N(r.at,ta+1.6);items.push({spr:r.who,w:320,x:1650,y:730,r:4,in:['from',ra-.1],from:[2300,730,10]},lab(r.text,1010,810,{style:r.style||'yel',size:60,fit:820,r:2,in:['slap',ra+.1]}),{ink:'M1470 760 q-30 20 -50 34',color:'ink',w:8,draw:[ra,ra+.15]})}
 return mk(o,{board:'cream',mood:'warm'},items,(a,b)=>[[a,900,540,1.1],[r?N(r.at,ta+1.6)-.3:ob?oa:b,940,540,1.04],[b,1000,550,1]])};

/* 14. TRANSFORM  A becomes B */
S.transform=o=>{need(o,['from','to'],'transform');const t=o.at,f=N(o.flipAt,t+1.2),A_=o.from,B_=o.to;
 return mk(o,{board:'mint',mood:'sneaky'},[lab(o.title,960,125,{style:'blk',size:60,fit:1400,in:['pop',N(o.titleAt,t+.15)]}),
  {dots:250,color:'blue',op:.2,x:520,y:520},{spr:A_.spr,w:N(A_.w,380),x:520,y:520,r:-4,in:['pop',N(A_.at,t+.1)]},lab(A_.label,520,820,{style:'wht',size:58,fit:720,in:['pop',N(A_.at,t+.1)+.2]}),
  {ink:'M780 520 q180 -70 360 0',color:'red',w:14,arrow:true,draw:[f-.35,f]},lab(o.arrowLabel,960,380,{style:'red',size:46,fit:420,r:-4,in:['pop',f-.2]}),
  {dots:250,color:'red',op:.2,x:1400,y:520},{spr:B_.spr,w:N(B_.w,380),x:1400,y:520,r:4,flipIn:f,bounce:[f+.2,.5,12]},lab(B_.label,1400,820,{style:B_.style||'yel',size:58,fit:720,r:2,in:['slap',f+.25]})],
  (a,b)=>[[a,900,540,1.06],[f-.5,900,540,1.06],[f+.1,1020,540,1.06],[f+1,1020,540,1.06],[Math.min(b,f+1.7),960,540,1],[b,960,540,1.03]])};

/* 15. FOCUS  one object, up to four call-outs pointing at it */
S.focus=o=>{need(o,['spr'],'focus');const t=o.at,w=N(o.w,480),nn=(o.notes||[]).length,cx=nn===1?1160:960,items=[{dots:340,color:o.color||'yel',op:.28,x:cx,y:570},{spr:o.spr,w,x:cx,y:570,r:-2,in:['rise',t+.05],bounce:[t+.5,.4,8]},lab(o.label,960,125,{style:'blk',size:66,fit:1300,in:['slap',N(o.labelAt,t+.3)]})];
 const pos=nn===1?[[470,520,1]]:[[340,380,1],[1580,380,-1],[340,830,1],[1580,830,-1]];(o.notes||[]).slice(0,4).forEach((nt,i)=>{const [x,y,d]=pos[i],a=N(nt.at,t+1+i*1.1),tx=cx-d*(w/2-20),ty=nn===1?570:y<600?500:650,sz=nn===1?64:54;
  items.push(lab(nt.text,x,y,{style:nt.style||['yel','wht','wht','yel'][i],size:sz,fit:nn===1?620:560,r:d*2,in:['from',a,.3],from:[x-d*900,y,-d*10]}),{ink:`M${x+d*(nn===1?330:290)} ${y} Q${(x+d*290+tx)/2} ${y-(nn===1?70:0)} ${tx} ${ty}`,color:'ink',w:8,arrow:true,draw:[a+.2,a+.5]})});
 return mk(o,{board:'graph',mood:'bright'},items,(a,b)=>[[a,960,560,1.16],[a+1,960,550,1],[b,960,550,1.05]])};

/* 16. END  the take-away */
S.end=o=>{need(o,['text'],'end');const t=o.at,ta=N(o.textAt,t+.4),hero=o.hero;
 return mk(o,{board:'cream',mood:'bright',enter:'up'},[hero&&{dots:320,color:'yel',op:.3,x:470,y:630},hero&&{spr:hero,w:400,x:470,y:630,r:-3,in:['from',t+.05],from:[-400,630,-10],bounce:[ta+.2,.6,16]},
  lab(o.text,hero?1290:960,o.sub?300:400,{style:o.style||'grn',size:92,fit:hero?1000:1500,in:['slap',ta]}),lab(o.sub,hero?1290:960,o.object?520:610,{style:'wht',size:60,fit:hero?1000:1400,r:2,in:['pop',N(o.subAt,ta+.9)]}),
  o.object&&{spr:o.object,w:N(o.objectW,o.sub?270:360),x:hero?1230:900,y:o.sub?830:820,r:4,in:['from',N(o.objectAt,ta+.3)],from:[2400,850,20]},
  o.stamp&&{spr:o.stamp==='no'?'stamp_no':'stamp_ok',w:210,x:hero?1660:1500,y:840,r:-12,in:['slap',N(o.stampAt,ta+.5)]},
  o.confetti===false?null:{confetti:[ta+.05,200,1720]},
  ...(o.echo===false||!(o.echo||o.object)?[]:[0,1,2,3,4,5].map(i=>{const sp=[].concat(o.echo||o.object),x=[130,120,1820,1000,1840,660][i],y=[170,950,980,1010,620,110][i],a=ta+.3+i*.09;
    return {spr:sp[i%sp.length],w:150+FX.rnd(i+2)*40,x,y,r:FX.rnd(i)*30,in:['from',a,.35],from:[x<960?-300:2300,y,40],float:[8,10,4+i%3],sway:[4,3],deco:true,bleed:true,over:true}}))],(a,b)=>[[a,960,540,1.05],[b,960,540,1]])};

/* free scene: the raw spec from SKILL.md "Scene spec" */
S.raw=o=>o;
for(const k in S){const f=S[k];S[k]=o=>{const s=f(o);if(s&&!s._tpl)s._tpl=k;if(k==='title'||k==='twist'||k==='bignum')s._typo=1;return s}}
window.S=S;window.REGIONS=REG;window.TPL={mk,lab,N,need,wrap};
const F0=window.FILM;window.FILM=spec=>{F0(spec);const sc=window.SPEC.scenes;sc.forEach((s,i)=>{if(s.camf){s.cam=s.camf(s.at,sc[i+1]?sc[i+1].at:window.SPEC.dur);s.camf=null}if(s.cam)s.cam=s.cam.filter(k=>k&&!isNaN(k[0])).sort((a,b)=>a[0]-b[0]);for(const it of s.items||[])for(const k in it)if(it[k]===null)delete it[k]})};
})();
