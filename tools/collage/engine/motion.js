/* Motion rigs (M.*), the free stage (S.stage) and the motion templates built on them.
   A rig returns a list of items: spread it into a scene (`...M.flow({...})`), or use it through S.stage / the templates. See SKILL.md. */
(function(){
const {mk,lab,N,need}=window.TPL,R=FX.rnd,S=window.S,M={};
const AS=n=>(window.ASSETS||{})[n],hOf=(spr,w)=>{const a=AS(spr);return a?w*a.h/a.w:w*1.1};
const fmt=(v,o)=>(o.prefix||'')+(o.year||(!o.prefix&&!o.suffix&&v>=1000&&v<3000&&o.year!==false&&o._yr)?String(Math.round(v)):Math.round(v).toLocaleString('en-IN'))+(o.suffix||'');
const bez=(a,b,arc,n)=>{const m=[(a[0]+b[0])/2,(a[1]+b[1])/2+2*(arc||0)],p=[];n=n||14;for(let i=0;i<=n;i++){const u=i/n,v=1-u;p.push([v*v*a[0]+2*u*v*m[0]+u*u*b[0],v*v*a[1]+2*u*v*m[1]+u*u*b[1]])}return p};
M.path=bez;

/* a stream of things flying from one place into another (money into a bank, people into a city) */
M.flow=o=>{const person=/^(wo)?man|king|queen|thief/.test(o.spr),n=N(o.n,8),fly=N(o.fly,person?.9:.62),dur=Math.max(fly+.05,N(o.dur,1.5)),w=N(o.w,140),out=[],hits=[];
 for(let i=0;i<n;i++){const ti=o.at+(n>1?i*(dur-fly)/(n-1):0),st=o.starts?o.starts[i%o.starts.length]:[o.from[0]+R(i+3)*N(o.spread,50)*2,o.from[1]+R(i+11)*N(o.spread,50)*2];
  out.push({spr:o.spr,w,x:st[0],y:st[1],r:R(i)*(person?6:24),face:person,along:bez(st,o.to,N(o.arc,person?-40:-170)*(.7+R(i+9)*.7)),travel:[ti,ti+fly,person?'lin':'io'],in:o.starts?['cut',ti-.02]:['pop',ti-.06,.1],out:['cut',ti+fly],keys:[[ti,ti+fly,{sc:N(o.endScale,person?.75:.5),r:R(i)*(person?8:120)}]],wob:0,over:true,bleed:true});hits.push(+(ti+fly).toFixed(3))}
 out.hits=hits;return out};

/* a tear-off calendar: the top page flies away at each time in flips */
M.calendar=o=>{const W=N(o.w,300),H=W*1.08,id=o.id||'cal',x=o.x,y=o.y,P=o.pages,fl=o.flips||[],at=N(o.at,0),out=[
  {paper:[W+22,H+22],color:'#3A3530',x:x+5,y:y+8,r:N(o.r,-3),in:['pop',at],wob:0,over:true},
  {paper:[W,H],color:'wht',id,x,y,r:N(o.r,-3),in:['pop',at],wob:0,over:true},
  {paper:[W,H*.25],color:'red',x,y:y-H*.375,r:N(o.r,-3),in:['pop',at],wob:0,over:true},
  o.head&&{txt:o.head,size:W*.12,color:'#FFF6E8',x,y:y-H*.375,r:N(o.r,-3),in:['pop',at],wob:0,over:true}];
 for(let k=P.length-1;k>=0;k--){const pid=id+'_p'+k,s=String(P[k]),n=FX.count(s),size=Math.min(W*.44,W*.84/(n*(/^[\x00-\x7F]*$/.test(s)?.6:.95)));
  out.push({paper:[W*.9,H*.64],color:'#FFFDF6',id:pid,x,y:y+H*.115,r:N(o.r,-3),in:['pop',at],out:k<P.length-1&&fl[k]!=null?['fly',fl[k],.55,k%2?1:-1]:null,wob:0,over:true},
   {txt:s,font:/^[\x00-\x7F]*$/.test(s)?'fat':'serif',size,color:'#161616',keep:true,follow:pid,dx:0,dy:0,wob:0,over:true})}
 return out.filter(Boolean)};

/* a clock whose hands spin while time passes */
M.clock=o=>{const r=N(o.r,150),x=o.x,y=o.y,at=N(o.at,0),sp=o.spin||[at,at+2],tu=N(o.turns,2),d=2*r,tk=Array.from({length:12},(_,i)=>{const a=i*Math.PI/6;return `<line x1="${r+Math.sin(a)*r*.78}" y1="${r-Math.cos(a)*r*.78}" x2="${r+Math.sin(a)*r*.9}" y2="${r-Math.cos(a)*r*.9}" stroke="#161616" stroke-width="${i%3?5:10}" stroke-linecap="round"/>`}).join('');
 return [{shape:`<circle cx="${r+7}" cy="${r+10}" r="${r}" fill="rgba(0,0,0,.3)"/><circle cx="${r}" cy="${r}" r="${r-8}" fill="#FBF8F0" stroke="#161616" stroke-width="16"/>${tk}`,box:[d,d],x,y,in:['pop',at],wob:0,over:true,id:o.id},
  {shape:`<line x1="${r}" y1="${r}" x2="${r}" y2="${r*.5}" stroke="#161616" stroke-width="16" stroke-linecap="round"/>`,box:[d,d],pivot:'50% 50%',x,y,r:50,in:['pop',at],spin:[360*tu/12/(sp[1]-sp[0]),sp[0],sp[1]],wob:0,over:true},
  {shape:`<line x1="${r}" y1="${r}" x2="${r}" y2="${r*.24}" stroke="#D8402B" stroke-width="10" stroke-linecap="round"/><circle cx="${r}" cy="${r}" r="13" fill="#161616"/>`,box:[d,d],pivot:'50% 50%',x,y,in:['pop',at],spin:[360*tu/(sp[1]-sp[0]),sp[0],sp[1]],wob:0,over:true}]};

/* a pile that grows piece by piece */
M.stack=o=>{const n=N(o.n,6),w=N(o.w,200),dy=N(o.dy,w*.17),st=N(o.step,.1);return Array.from({length:n},(_,i)=>({spr:o.spr,w,id:o.id?o.id+i:null,x:o.x+R(i+2)*w*.12,y:o.y-i*dy,r:R(i)*8,in:['from',o.at+i*st,.22],from:[o.x+R(i)*200,o.y-900,R(i)*60],wob:.3,over:true}))};

/* things falling through the frame */
M.rain=o=>{const L=o.sprs||[o.spr],n=N(o.n,12),du=N(o.dur,1.3),w=N(o.w,130);return Array.from({length:n},(_,i)=>{const ti=o.at+(i/n)*du*.6+Math.abs(R(i))*.15,x=N(o.x0,120)+(i*.618%1)*(N(o.x1,1800)-N(o.x0,120)),f=.75+Math.abs(R(i+4))*.5;
  return {spr:L[i%L.length],w:w*(.75+Math.abs(R(i+7))*.6),x,y:-220,r:R(i)*40,in:['cut',ti],keys:[[ti,ti+f,{y:1320,r:R(i)*160},'i3']],out:['cut',ti+f],wob:0,over:true,bleed:true}})};

/* one becomes many: copies fly out from a centre and stay */
M.burst=o=>{const n=N(o.n,8),w=N(o.w,130),r=N(o.r,380),st=N(o.step,.05),a0=N(o.a0,-90);return Array.from({length:n},(_,i)=>{const a=(a0+i*360/n+R(i)*14)*Math.PI/180,rr=r*(.8+Math.abs(R(i+3))*.4),ti=o.at+i*st;
  return {spr:o.spr,w:w*(.8+Math.abs(R(i+5))*.4),id:o.id?o.id+i:null,x:o.x,y:o.y,r:R(i)*20,in:['pop',ti,.1],keys:[[ti,ti+.45,{x:o.x+Math.cos(a)*rr*N(o.sx,1.35),y:o.y+Math.sin(a)*rr*.8},'o3']],float:[6,8,3+i%3],wob:.5,over:true,bleed:true}})};

/* a line chart drawn on a paper card, a dot riding the line */
M.chart=o=>{const v=o.pts,w=N(o.w,760),h=N(o.h,400),x=o.x,y=o.y,at=o.at,du=N(o.dur,1.6),mx=N(o.max,Math.max(...v)*1.12),mn=N(o.min,Math.min(0,...v)),x0=x-w/2,y1=y+h/2,
  P=v.map((q,i)=>[x0+i*w/(v.length-1),y1-(q-mn)/(mx-mn)*h]),col=o.color||'red',end=P[P.length-1],out=[
  {paper:[w+190,h+210],color:'wht',x,y:y+10,r:N(o.r,-1.5),in:['from',at-.45,.4],from:[x,y+1000,6],wob:0,over:true},
  ...[.25,.5,.75,1].map(f=>({ink:`M${x0} ${y1-f*h} H${x0+w}`,color:'grey',w:3,op:.35,draw:[at-.2,at-.05]})),
  {ink:`M${x0} ${y1-h-20} V${y1} H${x0+w+20}`,color:'ink',w:8,draw:[at-.3,at-.02]},
  {ink:'M'+P.map(p=>p[0].toFixed(0)+' '+p[1].toFixed(0)).join(' L'),color:col,w:13,draw:[at,at+du],ease:'lin'},
  {shape:`<circle cx="20" cy="20" r="15" fill="#FBF8F0" stroke="#161616" stroke-width="7"/>`,box:[40,40],x:P[0][0],y:P[0][1],along:P,travel:[at,at+du,'lin'],in:['pop',at-.05,.1],wob:0,over:true},
  ...(o.labels||[]).map((s,i)=>s==null?null:{txt:String(s),size:34,color:'#5B6470',x:P[i][0],y:y1+38,in:['fade',at-.2],wob:0,over:true}),
  o.endLabel===false?null:{lab:fmt(v[v.length-1],o),style:col==='grn'?'grn':'red',size:60,x:Math.min(end[0]+10,x0+w-60),y:end[1]-74,r:-3,in:['slap',at+du],over:true},
  o.startLabel?{lab:fmt(v[0],o),style:'blk',size:44,x:P[0][0]+70,y:P[0][1]-56,r:2,in:['pop',at+.05],over:true}:null];
 return out.filter(Boolean)};

/* a balance: the heavier side goes down */
M.scale=o=>{const w=N(o.w,760),x=o.x,y=o.y,at=o.at,tip=N(o.tip,10),du=N(o.dur,.7),ta=N(o.tipAt,at+.8),sn=Math.sin(tip*Math.PI/180)*w/2,pw=N(o.pw,230),out=[
  {shape:`<path d="M90 0 L180 300 H0Z" fill="#3A3530"/><rect x="-60" y="290" width="300" height="34" rx="10" fill="#161616"/>`,box:[180,320],x,y:y+175,in:['rise',at-.3],wob:0,over:true},
  {shape:`<rect x="0" y="10" width="${w}" height="24" rx="12" fill="#161616"/><circle cx="${w/2}" cy="22" r="26" fill="#D8402B" stroke="#161616" stroke-width="7"/>`,box:[w,44],pivot:'50% 50%',x,y,in:['pop',at-.1],keys:[[ta,ta+du,{r:tip},'back']],wob:0,over:true}];
 [[o.left,-1],[o.right,1]].forEach(([d,s])=>{if(!d)return;const px=x+s*w/2,hh=hOf(d.spr,N(d.w,pw)),py=y-hh/2-18;
  out.push({spr:d.spr,w:N(d.w,pw),x:px,y:py,in:['from',N(d.at,at+.1+(s>0?.3:0)),.3],from:[px,py-800,s*20],keys:[[ta,ta+du,{y:py+s*sn},'back']],over:true});
  if(d.label)out.push(lab(d.label,px,y+135+Math.abs(sn),{style:d.style||'wht',size:48,fit:420,in:['pop',N(d.at,at+.1+(s>0?.3:0))+.25],over:true}))});
 return out};

/* hand-drawn marks */
M.mark=(kind,x,y,rx,ry,t,color)=>kind==='cross'?[{ink:`M${x-rx} ${y-ry} L${x+rx} ${y+ry} M${x+rx} ${y-ry} L${x-rx} ${y+ry}`,color:color||'red',w:20,draw:[t,t+.3]}]:
  kind==='tick'?[{ink:`M${x-rx*.6} ${y} l${rx*.4} ${ry*.5} l${rx*.9} ${-ry*1.2}`,color:color||'grn',w:20,draw:[t,t+.3]}]:
  kind==='underline'?[{ink:`M${x-rx} ${y+ry} q${rx} 18 ${2*rx} -4`,color:color||'red',w:12,draw:[t,t+.3]}]:
  [{ink:`M${x-rx} ${y+6} a${rx} ${ry} 0 1 1 ${2*rx} 0 a${rx} ${ry*1.04} 0 1 1 ${-2*rx-14} -10`,color:color||'red',w:11,draw:[t,t+.4]}];

/* ---------------------------------------------------------------- the free stage */
const POS={left:[400,560],center:[960,560],right:[1520,560],topleft:[400,300],top:[960,290],topright:[1520,300],bottomleft:[400,810],bottom:[960,820],bottomright:[1520,810],farleft:[280,560],farright:[1640,560],midleft:[680,560],midright:[1240,560]};
const pos=p=>{if(Array.isArray(p))return p;if(!POS[p])throw new Error('S.stage: position "'+p+'" is not one of '+Object.keys(POS).join(' ')+' or [x,y]');return POS[p]};
S.stage=o=>{need(o,['actors','beats'],'stage');const t=o.at,items=[],top=[],A={},cam=[[t,960,540,1.03]],beats=o.beats.slice().sort((a,b)=>a.at-b.at);let ai=0;
 const who=n=>{if(!A[n])throw new Error('S.stage: no actor named "'+n+'" (actors: '+Object.keys(o.actors).join(', ')+')');return A[n]};
 const entersLater={};for(const b of beats)for(const n of [].concat(b.enter||[]))entersLater[n]=b.at;
 const edge=(x,y)=>x<700?[-380,y,-14]:x>1220?[2300,y,14]:y<480?[x,-420,8]:[x,1500,-8];
 const add=(name,d,tin)=>{const [x,y]=pos(d.pos||'center'),a={name,x,y,def:d,parts:[],sc:1};A[name]=a;
  if(d.spr){const w=N(d.w,d.big?470:d.small?220:340),h=hOf(d.spr,w);a.w=w;a.h=h;if(d.dots!==false)items.push({dots:Math.max(w,h)*.62,color:d.dots||['yel','blue','red','grn'][ai%4],op:.22,x,y,in:['fade',tin+.1],id:name+'_halo'});
   const it={spr:d.spr,w,id:name,x,y,r:N(d.r,R(ai+1)*5),flipX:d.flipX,in:d.in==='pop'?['pop',tin]:d.in==='flip'?null:['from',tin,.36],from:edge(x,y),keys:[],bump:[],over:true};if(d.in==='flip')it.flipIn=tin;items.push(it);a.cur=it;a.parts.push(it);
   if(d.label){const tg=lab(d.label,x,y+h/2+46,{style:d.style||'wht',size:46,fit:Math.max(300,w+90),id:name+'_tag',in:['pop',tin+.28],keys:[]});top.push(tg);a.tag=tg}}
  else if(d.group){const g=d.group,n=N(g.n,8),cols=N(g.cols,Math.min(n,n<=5?n:Math.ceil(n/2))),w=N(g.w,170),dx=N(g.dx,w*1.08),dy=N(g.dy,hOf(g.spr,w)*1.1),rows=Math.ceil(n/cols);a.w=cols*dx;a.h=rows*dy;a.cells=[];a.left=0;
   for(let i=0;i<n;i++){const cx=x-(cols-1)*dx/2+(i%cols)*dx,cy=y-(rows-1)*dy/2+Math.floor(i/cols)*dy,it={spr:g.spr,w,id:name+i,x:cx,y:cy,r:R(i)*8,in:['from',tin+i*.07,.28],from:[cx+R(i)*300,y>540?1500:-420,R(i)*50],keys:[],over:true};items.push(it);a.cells.push(it);a.parts.push(it)}
   if(d.label){const tg=lab(d.label,x,y+a.h/2+40,{style:d.style||'wht',size:46,fit:Math.max(360,a.w),in:['pop',tin+.3],keys:[],over:true});top.push(tg);a.tag=tg}}
  else if(d.calendar){const w=N(d.w,300),fl=beats.filter(b=>[].concat(b.flip||[]).includes(name)).map(b=>b.at);a.w=w;a.h=w*1.08;items.push(...M.calendar({x,y,w,pages:d.calendar,flips:fl,at:tin,id:name,head:d.head}))}
  else if(d.clock){a.w=a.h=2*N(d.r,140);const sp=d.clock===true?[tin,tin+6]:d.clock;items.push(...M.clock({x,y,r:N(d.r,140),at:tin,spin:sp,turns:N(d.turns,3),id:name}))}
  else if(d.stack){const s=d.stack,w=N(s.w,220);a.w=w;a.h=hOf(s.spr,w)+N(s.n,6)*w*.17;a.y=y-a.h/4;items.push(...M.stack({spr:s.spr,n:s.n,w,x,y:y+a.h/4,at:N(s.at,tin),step:s.step,id:name}))}
  else if(d.num){const q=d.num;a.val=N(q.from,0);q._yr=a.val>=1000&&a.val<3000;a.fmt=q;a.w=N(d.fw,520);a.h=150;const it={lab:fmt(a.val,q),style:d.style||'wht',size:N(d.size,110),fw:a.w,font:'serif',id:name,x,y,r:N(d.r,-2),in:['pop',tin],says:[],bump:[],keys:[],over:true};top.push(it);a.cur=it;
   if(d.label)top.push(lab(d.label,x,y-118,{style:'blk',size:42,fit:a.w,in:['pop',tin+.1],over:true}))}
  else if(d.text!=null){a.w=N(d.fit,700);a.h=120;const it=lab(d.text,x,y,{style:d.style||'yel',size:N(d.size,72),fit:a.w,id:name,in:[d.slap===false?'pop':'slap',tin],says:[],keys:[],over:true});if(d.fw)it.fw=d.fw;top.push(it);a.cur=it}
  else throw new Error('S.stage: actor "'+name+'" needs one of spr / group / calendar / clock / stack / num / text');ai++};
 Object.keys(o.actors).forEach((n,i)=>{if(entersLater[n]==null)add(n,o.actors[n],N(o.actors[n].at,t+.06+i*.14))});
 const says={};let lastCam=t;
 const camTo=(bt,pts,z)=>{if(!pts.length)return;const fx=pts.reduce((s,p)=>s+p[0],0)/pts.length,fy=pts.reduce((s,p)=>s+p[1],0)/pts.length,sp=Math.max(...pts.map(p=>Math.abs(p[0]-fx)),0),
   zz=N(z,sp<120?1.06:1.02),k=z?.6:.14,prev=cam[cam.length-1];if(bt-.5>prev[0]+.25)cam.push([bt-.5,prev[1],prev[2],prev[3]]);cam.push([Math.max(bt+.12,prev[0]+.3),960+(fx-960)*k,540+(fy-540)*k*.8,zz]);lastCam=bt};
 for(let bi=0;bi<beats.length;bi++){const b=beats[bi],bt=b.at,foc=[],nb=beats.slice(bi+1).find(q=>q.at-bt>=.9);
  for(const n of [].concat(b.enter||[])){add(n,o.actors[n],bt);foc.push([A[n].x,A[n].y])}
  for(const n of [].concat(b.exit||[])){const a=who(n);for(const p of a.parts.concat(a.tag||[])){const e=edge(a.x,a.y);p.out=['to',bt,.35];p.to=[e[0],p.y+(p._oy||0)]}items.forEach(it=>{if(it.id===n+'_halo')it.out=['fade',bt]});a.gone=1}
  if(b.flow){const f=b.flow,src=typeof f.from==='string'?who(f.from):null,dst=typeof f.to==='string'?who(f.to):null,fp=src?[src.x,src.y]:pos(f.from),tp=dst?[dst.x,dst.y]:pos(f.to),spr=f.spr||(src&&src.def.group&&src.def.group.spr)||'note100';let starts=null,n=N(f.n,8);
   if(src&&src.cells&&f.take!==false){const c=src.cells.slice(src.left,src.left+n);n=c.length;starts=c.map(q=>[q.x,q.y]);const fly=N(f.fly,.62),du=Math.max(fly+.05,N(f.dur,1.5));c.forEach((q,i)=>{q.out=['cut',bt+(n>1?i*(du-fly)/(n-1):0)-.02]});src.left+=n}
   const fl=M.flow({spr,n,from:fp,to:tp,at:bt,dur:f.dur,w:N(f.w,starts?src.cells[0].w:140),arc:f.arc,starts,fly:f.fly,endScale:f.endScale});top.push(...fl);
   if(dst&&dst.cur&&dst.cur.bump)dst.cur.bump.push(...fl.hits);if(f.count){const c=typeof f.count.who==='string'?who(f.count.who):null;if(c)numTo(c,f.count.to,fl.hits[0],fl.hits[fl.hits.length-1]-fl.hits[0])}
   foc.push(fp,tp)}
  if(b.move){const m=b.move,a=who(m.who),[nx,ny]=pos(m.to),du=N(m.dur,.6),dx=nx-a.x,dy=ny-a.y;for(const p of a.parts.concat(a.tag||[])){p._ox=(p._ox||0)+dx;p._oy=(p._oy||0)+dy;(p.keys=p.keys||[]).push([bt,bt+du,{x:p.x+p._ox,y:p.y+p._oy,arc:m.arc},'io'])}
   items.forEach(it=>{if(it.id===m.who+'_halo'&&!it.out)it.out=['fade',bt]});a.x=nx;a.y=ny;foc.push([nx,ny])}
  if(b.swap){const s=b.swap,a=who(s.who),old=a.cur,w=N(s.w,a.w),it={spr:s.to,w,id:s.who+'_'+bt.toFixed(2),x:a.x,y:a.y,r:old.r,flipIn:bt+.12,keys:[],bump:[],over:true};old.flipOut=bt;items.push(it);a.cur=it;a.parts=[it];a.h=hOf(s.to,w);foc.push([a.x,a.y])}
  if(b.say){const s=b.say,a=who(s.who),up=s.side?s.side==='up':a.y>430,ly=up?a.y-a.h/2-70:a.y+a.h/2+(a.tag?130:70),lx=Math.max(330,Math.min(1590,a.x+N(s.dx,0)));if(says[s.who]&&!says[s.who].out)says[s.who].out=['pop',bt-.05];
   const it=lab(s.text,lx,ly,{style:s.style||'yel',size:N(s.size,56),fit:N(s.fit,600),r:R(bt)*5,in:['slap',bt],out:s.until?['pop',s.until]:s.hold||!nb?null:['pop',nb.at-.06]});top.push(it);says[s.who]=it;foc.push([a.x,(a.y+ly)/2])}
  if(b.count){const c=b.count,a=who(c.who);numTo(a,c.to,bt,N(c.dur,.9));foc.push([a.x,a.y])}
  if(b.retext){const a=who(b.retext.who);(a.cur.says=a.cur.says||[]).push([bt,String(b.retext.text).replace(/\n/g,'<br>')]);(a.cur.bump=a.cur.bump||[]).push(bt);if(!a.cur.fw)a.cur.fw=a.w;foc.push([a.x,a.y])}
  for(const n of [].concat(b.flip||[]))foc.push([who(n).x,who(n).y]);
  for(const n of [].concat(b.shake||[])){const a=who(n);if(a.cur)a.cur.shake=[bt,bt+.5,10];foc.push([a.x,a.y])}
  for(const n of [].concat(b.bounce||[])){const a=who(n);if(a.cur)a.cur.bounce=[bt,.6,26];foc.push([a.x,a.y])}
  if(b.grow){const g=b.grow,a=who(g.who);for(const p of a.parts)(p.keys=p.keys||[]).push([bt,bt+N(g.dur,.6),{sc:g.to},'back']);a.sc=g.to;foc.push([a.x,a.y])}
  if(b.mark){const m=b.mark,a=who(m.who);top.push(...M.mark(m.kind||'circle',a.x,a.y,a.w*.5*a.sc+24,Math.max(60,a.h*.5*a.sc+20)*(m.kind==='cross'||m.kind==='tick'?.7:1),bt,m.color));foc.push([a.x,a.y])}
  if(b.arrow){const r=b.arrow,p=typeof r.from==='string'?who(r.from):null,q=typeof r.to==='string'?who(r.to):null,a=p?[p.x,p.y]:pos(r.from),c=q?[q.x,q.y]:pos(r.to),dx=c[0]-a[0],dy=c[1]-a[1],L=Math.hypot(dx,dy)||1,ux=dx/L,uy=dy/L,g0=(p?Math.max(p.w,p.h)*.5:0)+26,g1=(q?Math.max(q.w,q.h)*.5:0)+34,
    s0=[a[0]+ux*g0,a[1]+uy*g0],s1=[c[0]-ux*g1,c[1]-uy*g1],mx=(s0[0]+s1[0])/2-uy*N(r.curve,60),my=(s0[1]+s1[1])/2+ux*N(r.curve,60)-Math.abs(ux)*40;
   top.push({ink:`M${s0[0].toFixed(0)} ${s0[1].toFixed(0)} Q${mx.toFixed(0)} ${my.toFixed(0)} ${s1[0].toFixed(0)} ${s1[1].toFixed(0)}`,color:r.color||'red',w:11,arrow:true,draw:[bt,bt+.4]});
   if(r.label)top.push(lab(r.label,mx,my-48,{style:r.style||'blk',size:44,fit:420,in:['pop',bt+.25],over:true}));foc.push(a,c)}
  if(b.text){const x=b.text,[tx,ty]=pos(x.pos||'top');top.push(lab(x.text,tx,ty,{style:x.style||'red',size:N(x.size,76),fit:N(x.fit,900),r:R(bt)*5,in:[x.pop?'pop':'slap',bt],out:x.until?['pop',x.until]:null}));foc.push([tx,ty])}
  if(b.rain)top.push(...M.rain(Object.assign({at:bt},b.rain)));
  if(b.burst){const u=b.burst,a=typeof u.from==='string'?who(u.from):null,c=a?[a.x,a.y]:pos(u.from||'center');items.push(...M.burst(Object.assign({x:c[0],y:c[1],at:bt},u)));foc.push(c)}
  if(b.stamp){const a=who(b.stamp.who);top.push({spr:b.stamp.kind==='no'?'stamp_no':'stamp_ok',w:190,x:a.x+a.w*.34,y:a.y-a.h*.3,r:-12,flipIn:bt,over:true});foc.push([a.x,a.y])}
  if(b.focus==='wide')camTo(bt,[[960,540]],1);else if(b.focus)camTo(bt,[].concat(b.focus).map(n=>[who(n).x,who(n).y]),b.zoom);else if(b.cam!==false)camTo(bt,foc,b.zoom)}
 function numTo(a,to,t0,du){const n=Math.max(2,Math.round(du/.07));for(let i=1;i<=n;i++)a.cur.says.push([+(t0+du*i/n).toFixed(3),fmt(a.val+(to-a.val)*i/n,a.fmt)]);a.cur.bump.push(t0+du);a.val=to}
 if(o.title)top.unshift(lab(o.title,N(o.titleX,400),o.title&&FX.count(String(o.title))>13?112:92,{style:'blk',size:50,fit:620,r:-3,hud:true,in:['from',N(o.titleAt,t+.15),.3],from:[N(o.titleX,400),-200,-10]}));
 const sc=mk(o,{board:'cream',mood:'bright'},items.concat(top),(a,b)=>{const l=cam[cam.length-1];return cam.concat(b>l[0]+.4?[[b,l[1],l[2],l[3]*1.03]]:[])});sc._tpl='stage';return sc};
S.stage.positions=Object.keys(POS);

/* ---------------------------------------------------------------- motion templates */
/* FLOW  things pour from a source into a target while a number runs */
S.flow=o=>{need(o,['to'],'flow');const t=o.at,fa=N(o.flowAt,t+.9),n=N(o.n,10),item=o.item||'note100',actors={},beats=[];
 actors.src=o.from&&o.from.spr?{spr:o.from.spr,pos:'left',label:o.from.label,w:o.from.w}:{group:{spr:item,n,cols:o.cols,w:N(o.itemW,150)},pos:[540,o.counter?600:560],label:o.from&&o.from.label};
 actors.dst=Object.assign({spr:o.to.spr,pos:[1500,o.counter?620:560],big:true,label:o.to.label},o.to.w?{w:o.to.w}:{});
 if(o.counter)actors.num={num:{from:N(o.counter.from,0),prefix:o.counter.prefix,suffix:o.counter.suffix},pos:[1500,215],size:96,fw:N(o.counter.fw,520),label:o.counter.label};
 beats.push({at:fa,flow:{spr:item,n,from:'src',to:'dst',dur:N(o.dur,1.8),count:o.counter?{who:'num',to:o.counter.to}:null}});
 if(o.after)beats.push({at:N(o.after.at,fa+N(o.dur,1.8)+.3),text:{text:o.after.text,pos:[700,930],style:o.after.style||'red'},bounce:'dst',focus:'wide'});
 const sc=S.stage(Object.assign({},o,{actors,beats:beats.concat(o.beats||[])}));sc._tpl='flow';return sc};

/* TIME  calendar pages fly off, a clock spins, and one thing changes with the years */
S.time=o=>{need(o,['pages'],'time');const t=o.at,P=o.pages,fa=N(o.flipAt,t+.7),fe=N(o.flipEnd,fa+Math.max(.9,(P.length-1)*.45)),fl=o.flips||P.slice(1).map((_,i)=>fa+(P.length>2?i*(fe-fa)/(P.length-2):0)),ch=o.change,v=o.value,
  items=[...M.calendar({x:520,y:560,w:440,pages:P,flips:fl,at:t+.05,head:o.head,id:'cal'}),...M.clock({x:1010,y:250,r:118,at:t+.25,spin:[fa,fl[fl.length-1]+.4],turns:N(o.turns,P.length)})];
 if(ch){const ca=N(ch.at,fl[fl.length-1]+.15);items.push({dots:260,color:'yel',op:.25,x:1420,y:600},{spr:ch.from.spr,w:N(ch.from.w,380),x:1420,y:600,r:3,in:['from',t+.3,.35],from:[2400,600,20],flipOut:ca},{spr:ch.to.spr,w:N(ch.to.w,380),x:1420,y:600,r:-3,flipIn:ca+.12,bounce:[ca+.3,.5,14]},
   lab(ch.from.label,1420,890,{style:'wht',size:50,fit:500,fw:500,in:['pop',t+.55],says:ch.to.label?[[ca+.12,ch.to.label]]:null,bump:[ca+.12]}))}
 if(v){const n0=N(v.from,0);items.push(lab(v.label,1420,430,{style:'blk',size:46,fit:560,in:['pop',t+.4]}),{lab:(v.prefix||'')+'{v}'+(v.suffix||''),style:'wht',font:'serif',size:130,fw:600,x:1420,y:610,r:-2,in:['pop',t+.5],count:[fa,fl[fl.length-1]+.3,n0,v.to,N(v.step,1)],doneColor:v.color||'red',bump:[fl[fl.length-1]+.3]},
   v.spr&&{spr:v.spr,w:230,x:1420,y:860,r:4,in:['from',t+.6,.3],from:[1420,1400,10],keys:v.shrink?[[fa,fl[fl.length-1]+.3,{sc:v.shrink}]]:null})}
 const sc=mk(o,{board:'mint',mood:'warm'},[lab(o.title,400,92,{style:'blk',size:52,fit:620,hud:true,r:-3,in:['from',N(o.titleAt,t+.15),.3],from:[400,-200,-10]}),...items],(a,b)=>[[a,930,540,1.05],[fa,830,550,1.1],[fl[fl.length-1],860,550,1.1],[fl[fl.length-1]+.5,1090,555,1.1],[b,960,540,1]]);sc._tpl='time';return sc};

/* SPREAD  one becomes many */
S.spread=o=>{need(o,['spr'],'spread');const t=o.at,sa=N(o.spreadAt,t+.8),n=N(o.n,22),x=N(o.x,960),y=N(o.y,570),n1=Math.ceil(n*.25),n2=Math.ceil(n*.35),c=o.counter;
 const sc=mk(o,{board:'cream',mood:'tense'},[lab(o.title,400,92,{style:'blk',size:52,fit:620,hud:true,r:-3,in:['from',N(o.titleAt,t+.15),.3],from:[400,-200,-10]}),
  {ring:210,color:'red',w:6,x,y,spin:true,in:['fade',sa]},{ring:400,color:'red',w:5,x,y,spin:true,in:['fade',sa+.45]},
  {ring:640,color:'red',w:5,x,y,spin:true,in:['fade',sa+1]},...M.burst({spr:o.spr,n:n-n1-n2,x,y,r:640,at:sa+1,w:N(o.w,120)*.9,a0:-80}),...M.burst({spr:o.spr,n:n2,x,y,r:430,at:sa+.45,w:N(o.w,120),a0:-70}),...M.burst({spr:o.spr,n:n1,x,y,r:265,at:sa,w:N(o.w,120)*1.15}),
  {dots:230,color:'red',op:.25,x,y},{spr:o.from?o.from.spr:o.spr,w:N(o.fromW,300),x,y,r:-3,in:['from',t+.05,.35],from:[x,-400,10],bump:[sa,sa+.45],shake:[sa,sa+.9,6]},
  o.from&&lab(o.from.label,x,y+215,{style:'wht',size:46,fit:480,in:['pop',t+.4],over:true}),
  c&&{lab:(c.prefix||'')+'{v}'+(c.suffix||''),style:'red',font:'serif',size:100,fw:N(c.fw,460),x:1560,y:150,r:3,in:['pop',sa-.1],count:[sa,N(c.until,sa+1.4),N(c.from,1),c.to,N(c.step,1)],bump:[N(c.until,sa+1.4)],over:true},
  lab(o.result&&o.result.text,960,940,{style:o.result&&o.result.style||'red',size:66,fit:1300,in:['slap',N(o.result&&o.result.at,sa+1.9)],over:true})],
  (a,b)=>[[a,x,y,1.3],[sa,x,y,1.22],[sa+.6,x,y,1.08],[sa+1.5,960,540,1],[b,960,540,1.02]]);sc._tpl='spread';return sc};

/* WORDS  kinetic type: the line itself, word by word, as the picture */
S.words=o=>{need(o,['words'],'words');const t=o.at,W=o.words,n=W.length,ST=['yel','wht','red','blk','grn','blue'],rows=n<=3?n:Math.ceil(n/2),two=n>3,dy=Math.min(290,820/rows),y0=540-(rows-1)*dy/2,cam=[[t,960,540,1.06]],items=[],sz=rows<=2?140:rows===3?118:98;
 W.forEach((w,i)=>{const row=two?Math.floor(i/2):i,rt=two?i%2:row%2,x=two?(rt?1290:630):960+(rt?70:-70),y=y0+row*dy+R(i+4)*20,a=N(w.at,t+.2+i*.5);
  items.push(lab(w.t,x,y,{style:w.style||ST[(i+N(o.seed,0))%6],size:w.big?sz*1.2:sz,font:/^[\x00-\x7F]*$/.test(w.t)?'cond':'serif',fit:two?560:1100,r:R(i+2)*8,in:[i%3===1?'from':'slap',a,.22],from:[rt?2500:-600,y,R(i)*30]}));
  if(w.spr)items.push({spr:w.spr,w:N(w.w,two?170:230),x:two?(rt?1775:145):(rt?1700:220),y:y+6,r:R(i)*14,in:['from',a+.1,.3],from:[rt?2400:-400,y,20],bounce:[a+.4,.4,10],over:true,bleed:true});cam.push([a+.12,960+(x-960)*.25,540+(y-540)*.3,1.1])});
 const sc=mk(o,{board:'navy',mood:'tense',glow:[960,540,900,620]},[{rays:true,color:'rgba(255,255,255,.05)'},...items],(a,b)=>cam.concat([[b-.01,960,540,1]]));sc._tpl='words';sc._typo=1;return sc};

/* MONTAGE  many pictures slap into one overlapping collage */
S.montage=o=>{need(o,['sprs'],'montage');const t=o.at,L=o.sprs.map(s=>typeof s==='string'?{spr:s}:s),n=L.length,cols=n<=4?n:Math.ceil(n/2),rows=Math.ceil(n/cols),dx=Math.min(440,1560/cols),dy=rows>1?410:0,w0=N(o.w,rows>1?270:Math.min(340,dx*.9)),items=[],labs=[],cy=o.title?610:560;
 const P=L.map((s,i)=>{const c=i%cols,r=Math.floor(i/cols);return [960-(cols-1)*dx/2+c*dx+(r%2?dx*.16:-dx*.06)+R(i)*30,cy-(rows-1)*dy/2+r*dy+R(i+3)*26]});
 L.forEach((s,i)=>{const [x,y]=P[i],a=N(s.at,t+.15+i*N(o.step,.32)),e=[[x,-420],[2400,y],[x,1500],[-480,y]][i%4],asp=hOf(s.spr,1),w=N(s.w,Math.min(w0,w0*1.05/asp)),h=w*asp;
  items.push({paper:[Math.max(w,h)*1.12,Math.max(w,h)*1.12],color:['wht','yel','kraft','mint','wht','blue','red','wht'][i%8],x:x+R(i+6)*20,y:y+R(i+8)*20,r:R(i+1)*14,in:['from',a-.06,.3],from:[e[0],e[1],R(i)*50],css:'opacity:.92',over:true},
   {spr:s.spr,w,x,y,r:R(i+2)*10,in:['from',a,.3],from:[e[0],e[1],R(i)*60],bounce:[a+.3,.4,8],over:true});
  if(s.label)labs.push(lab(s.label,x,y+Math.max(w,h)*.56+14,{style:['blk','red','wht','yel'][i%4],size:42,fit:dx*.86,r:R(i+5)*5,in:['pop',a+.2]}))});
 const sc=mk(o,{board:'kraft',mood:'bright'},[...items,...labs,lab(o.title,960,105,{style:'blk',size:66,fit:1300,hud:true,in:['slap',N(o.titleAt,t+.2)],over:true})],(a,b)=>{const k=[[a,P[0][0]*.4+960*.6,P[0][1]*.4+560*.6,1.22]];L.forEach((s,i)=>{const at=N(s.at,t+.15+i*N(o.step,.32));k.push([at+.15,960+(P[i][0]-960)*.3,560+(P[i][1]-560)*.3,1.2-.19*(i+1)/n])});k.push([b,960,545,1]);return k});sc._tpl='montage';return sc};

/* INSIDE  the camera dives into a thing and shows what is in it */
S.inside=o=>{need(o,['outer','inner'],'inside');const t=o.at,rv=N(o.revealAt,t+1.3),n=N(o.n,7),iw=N(o.innerW,400);
 const sc=mk(o,{board:'cream',mood:'sneaky'},[
  {dots:330,color:'yel',op:.28,x:960,y:560,out:['fade',rv]},{spr:o.outer,w:N(o.outerW,520),x:960,y:560,r:-3,in:['from',t+.05,.35],from:[960,1500,-12],keys:[[rv,rv+.5,{sc:7,o:0,r:8},'i3']],out:['cut',rv+.5],over:true,bleed:true},
  lab(o.outerLabel,960,940,{style:'blk',size:58,fit:1000,in:['pop',N(o.outerAt,t+.4)],out:['pop',rv-.05]}),
  {paper:[2600,1500],color:o.insideColor||'navy',x:960,y:540,r:0,in:['fade',rv+.12,.3],wob:0,over:true,bleed:true},{dots:620,color:'blue',op:.3,x:960,y:540,in:['fade',rv+.3]},
  ...M.burst({spr:o.inner,n,x:960,y:540,r:430,at:rv+.5,w:iw*.36}),
  {spr:o.inner,w:iw,x:960,y:540,sc:.2,in:['pop',rv+.25,.3],keys:[[rv+.25,rv+.7,{sc:1},'back']],bounce:[rv+.7,.5,10],sway:[3,3],over:true},
  lab(o.label,960,940,{style:o.style||'yel',size:68,fit:1300,in:['slap',N(o.labelAt,rv+.7)],over:true}),
  ...(o.notes||[]).slice(0,2).map((nt,i)=>lab(nt.text,i?1570:350,i?185:195,{style:'wht',size:50,fit:520,r:i?3:-3,in:['from',N(nt.at,rv+1.2+i*.8),.3],from:[i?2500:-600,190,10]}))],
  (a,b)=>[[a,960,560,1.05],[rv-.1,960,560,1.2],[rv+.45,960,550,1.5],[rv+.9,960,540,1.02],[b,960,540,1.08]]);sc._tpl='inside';sc.sfx=(sc.sfx||[]).concat([[rv,'riser']]);return sc};

/* CHART  a line climbs (or falls) while a character reacts */
S.chart=o=>{need(o,['pts'],'chart');const t=o.at,da=N(o.drawAt,t+.7),du=N(o.dur,1.8),hero=o.hero,cx=hero?1180:960;
 const sc=mk(o,{board:'graph',mood:'tense'},[lab(o.title,hero?1180:960,95,{style:'blk',size:56,fit:900,hud:true,in:['from',N(o.titleAt,t+.15),.3],from:[hero?1180:960,-200,6]}),
  ...M.chart(Object.assign({x:cx,y:590,w:hero?880:1100,h:430,at:da,dur:du},o,{at:da,dur:du})),
  hero&&{spr:hero,w:330,x:300,y:640,r:-4,in:['from',t+.1,.35],from:[-400,640,-12],bounce:[da+du,.5,18]},
  hero&&o.heroAfter&&{spr:o.heroAfter,w:330,x:300,y:640,r:-4,flipIn:da+du+.1},
  lab(o.note&&o.note.text,hero?300:960,hero?930:985,{style:o.note&&o.note.style||'red',size:54,fit:520,in:['slap',N(o.note&&o.note.at,da+du+.3)],over:true})],
  (a,b)=>[[a,cx-80,560,1.1],[da,cx-200,640,1.2],[da+du,cx+200,470,1.2],[da+du+.6,960,540,1],[b,960,540,1.02]]);if(hero&&o.heroAfter)sc.items.find(i=>i.spr===hero).flipOut=da+du;sc._tpl='chart';return sc};

/* SCALE  two things on a balance: which one weighs more */
S.scale=o=>{need(o,['left','right'],'scale');const t=o.at,ta=N(o.tipAt,t+1.4);
 const sc=mk(o,{board:'cream',mood:'tense'},[lab(o.title,960,100,{style:'blk',size:60,fit:1200,hud:true,in:['from',N(o.titleAt,t+.15),.3],from:[960,-200,6]}),
  ...M.scale({x:960,y:590,w:1040,pw:290,left:o.left,right:o.right,tip:N(o.tip,o.heavier==='left'?-11:11),at:t+.3,tipAt:ta}),
  lab(o.result&&o.result.text,960,985,{style:o.result&&o.result.style||'red',size:64,fit:1300,in:['slap',N(o.result&&o.result.at,ta+.8)],over:true})],
  (a,b)=>[[a,960,560,1.1],[ta-.1,960,560,1.1],[ta+.5,960+(N(o.tip,o.heavier==='left'?-11:11)>0?170:-170),600,1.2],[ta+1.4,960,540,1],[b,960,540,1.04]]);sc._tpl='scale';return sc};

/* ---------------------------------------------------------------- every template scene gets layers, set dressing and a camera that keeps moving */
const hs=(a,b)=>{const v=Math.sin(a*127.1+(b||0)*311.7)*43758.5453;return v-Math.floor(v)};
const DOOD=[(x,y)=>`M${x-40} ${y} h80 M${x} ${y-40} v80 M${x-28} ${y-28} l56 56 M${x+28} ${y-28} l-56 56`,(x,y)=>`M${x-70} ${y} q18 -40 36 0 t36 0 t36 0 t36 0`,(x,y)=>`M${x-50} ${y-10} h30 M${x-10} ${y-10} h30 M${x+30} ${y-10} h30 M${x-30} ${y+22} h30 M${x+10} ${y+22} h30`,
 (x,y)=>`M${x-34} ${y} a34 34 0 1 1 68 0 a34 34 0 1 1 -68 0`,(x,y)=>`M${x-60} ${y+30} q60 -90 120 -20 M${x+60} ${y+10} l-34 -4 M${x+60} ${y+10} l-6 -34`];
const NOLAYER={map:1,twist:1,inside:1,words:1,raw:1},CORN=[[150,930],[1785,165],[1790,935],[135,170],[960,1035],[960,60]];
function layers(sc,i,seed,dress){const a=sc.at,dark=window.DARK(sc.board),v=Math.floor(hs(seed,i)*6),o=[],soft=dark?['#22354A','#1B2A3A','#2B4159']:['wht','kraft','mint'].filter(c=>c!==sc.board),acc=['yel','red','blue','grn'][Math.floor(hs(seed+3,i)*4)],
   P=(w,h,x,y,r,c,op,k)=>o.push({paper:[w,h],color:c,x,y,r,css:'opacity:'+op,in:['from',a+.02+k*.07,.5],from:[x<960?x-1700:x+1700,y+(k%2?500:-500),r+20],wob:0,deco:true,bleed:true,over:true}),
   Dt=(r,x,y,c,op)=>o.push({dots:r,color:c,op,x,y,in:['fade',a+.15],deco:true});
 if(sc._tpl!=='hook'){
  if(v===0){P(2500,300,960,900,-7,soft[0],.6,0);Dt(310,1660,190,acc,.22)}
  else if(v===1){P(760,1400,290,540,4,soft[0],.55,0);Dt(270,1700,900,acc,.22);P(330,80,1610,120,-7,acc,.8,1)}
  else if(v===2){P(1350,800,1180,610,-3,soft[0],.5,0);P(520,70,350,150,-5,acc,.8,1);Dt(230,190,930,acc,.2)}
  else if(v===3){P(1000,1000,1960,-40,45,soft[0],.55,0);P(1000,1000,-40,1120,45,soft[1]||soft[0],.55,1);Dt(250,300,220,acc,.18)}
  else if(v===4){P(2500,230,960,140,3,soft[1]||soft[0],.55,0);P(2500,170,960,975,-2,soft[0],.6,1);Dt(240,1720,560,acc,.18)}
  else{Dt(540,960,560,acc,.13);P(520,520,60,80,20,soft[0],.6,0);P(560,560,1900,1040,-25,soft[1]||soft[0],.6,1)}}
 const cs=[0,1,2,3].sort((p,q)=>hs(seed+p,i+9)-hs(seed+q,i+9));
 for(let k=0;k<2;k++){const [x,y]=CORN[cs[k]],d=DOOD[Math.floor(hs(seed+k*5,i+2)*DOOD.length)];o.push({ink:d(x<960?x+150:x-150,y<540?y+10:y-20),color:dark?'wht':(k?'ink':acc),w:8,op:dark?.4:.7,draw:[a+.35+k*.2,a+.7+k*.2],deco:true})}
 if(dress&&dress.length&&sc.dress!==false&&sc._tpl!=='hook')for(let k=0;k<(sc.dress||2);k++){const [x,y]=CORN[cs[(k+2)%4]],s=dress[(i*2+k+Math.floor(hs(seed,7)*dress.length))%dress.length],used=(sc.items||[]).some(it=>it&&it.spr===s);if(used)continue;
   o.push({spr:s,w:200+hs(seed+k,i)*50,x,y,r:(hs(seed+k,i+4)-.5)*36,in:['from',a+.25+k*.15,.45],from:[x<960?x-600:x+600,y<540?y-500:y+500,40],float:[9,11,5+k],sway:[3,4],deco:true,bleed:true,over:true})}
 return o}
function beats(sc,b){const K=sc.cam;if(!K||!K.length)return;const out=[K[0]];let flip=sc.at*7%2<1?1:-1;for(let j=1;j<K.length;j++){const p=out[out.length-1],q=K[j],gap=q[0]-p[0];if(gap>2.9){const n=Math.ceil(gap/2.4);for(let m=1;m<n;m++){const u=m/n;out.push([p[0]+gap*u,p[1]+(q[1]-p[1])*u+flip*36,p[2]+(q[2]-p[2])*u-flip*10,(p[3]+(q[3]-p[3])*u)*(flip>0?1.035:1)]);flip=-flip}}out.push(q)}
 const l=out[out.length-1];if(b-l[0]>2.9){const n=Math.ceil((b-l[0])/2.4);for(let m=1;m<=n;m++){out.push([l[0]+(b-l[0])*m/n,l[1]+flip*36,l[2],l[3]*(flip>0?1.035:1)]);flip=-flip}}sc.cam=out}
const F1=window.FILM;window.FILM=spec=>{F1(spec);const sp=window.SPEC,sc=sp.scenes,W=window.WARN=window.WARN||[];let seed=0;for(const r of (window.TIMINGS&&window.TIMINGS.lines)||[])for(const ch of String(r[2]||''))seed=(seed*31+ch.charCodeAt(0))%9973;seed=N(sp.seed,seed)/97;
 const cnt={};sc.forEach((s,i)=>{const b=sc[i+1]?sc[i+1].at:sp.dur,k=s._tpl;if(!k)return;cnt[k]=(cnt[k]||0)+1;
  if(i&&sc[i-1]._tpl===k&&k!=='stage')W.push(`plan: scenes ${i-1} and ${i} are both S.${k} - two scenes in a row must not look the same; use another template or S.stage`);
  if(b-s.at>8.5)W.push(`plan: scene ${i} (S.${k}) runs ${(b-s.at).toFixed(1)}s - split it: one idea, one scene, 3 to 7 seconds`);
  if(window.DARK(s.board))for(const d of s.items)if(d){if(d.lab!=null&&d.style==='blk')d.style='yel';if(d.ink&&(d.color==='ink'||d.color==null))d.color='wht';if(d.txt!=null&&!d.keep&&(d.color==='ink'||d.color==='#5B6470'))d.color='wht'}
  if(!NOLAYER[k]&&s.layers!==false)s.items=layers(s,i,seed,sp.dress).concat(s.items);
  if(k!=='map')beats(s,b)});
 for(const k in cnt)if(cnt[k]>3&&k!=='stage'&&k!=='map')W.push(`plan: S.${k} is used ${cnt[k]} times - at most 3; the film must not repeat itself`);
 const nraw=sc.filter(x=>!x._tpl).length;if(nraw*2<sc.length){
 if(sc.length>=6&&Object.keys(cnt).length+Math.max(0,(cnt.stage||0)-1)<5)W.push(`plan: only ${Object.keys(cnt).length} different templates in ${sc.length} scenes - use at least 5 kinds`);
 if(sc.length>=5&&!cnt.stage&&!cnt.flow&&!cnt.time&&!cnt.spread&&!cnt.count&&!cnt.crowd&&!cnt.map)W.push('plan: no scene shows something happening (S.stage, S.flow, S.time, S.spread, S.count, S.crowd, S.map) - the story needs action, not only pictures with labels');
}
 if(!sp.look)W.push('plan: choose a look for this film: FILM({look: ...}) - one of '+window.LOOKS.join(' '));
 if(!sp.dress)W.push('plan: give 4 to 6 sprites that belong to this film\'s world as set dressing: FILM({dress:[...]})')};
window.M=M;
})();
