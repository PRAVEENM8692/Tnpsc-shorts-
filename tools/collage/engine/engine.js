/* Paper-collage explainer engine. Do not edit or re-read this file: write scenes.js only (see SKILL.md).
   scenes.js calls FILM({dur, voice, scenes:[...]}). Every frame is a pure function of time: renderAt(t). */
(function(){
const C={cream:'#EADFC8',navy:'#17202B',yel:'#FFD21F',red:'#D8402B',ink:'#161616',grn:'#2F7D4F',wht:'#FBF8F0',kraft:'#D2B886',graph:'#F2EDDD',mint:'#DCE6DD',blue:'#2D6AA3',grey:'#8C97A3',brown:'#5A3A12'};
const LAB={yel:[C.yel,C.ink],blk:[C.ink,C.wht],red:[C.red,'#FFF6E8'],wht:[C.wht,C.ink],grn:[C.grn,'#FFF6E8'],blue:[C.blue,'#FFF6E8'],kraft:['#C9A772',C.ink]};
const FONT={sans:"'Anek Tamil'",serif:"'Noto Serif Tamil'",hand:"'Kavivanar'",cond:"'Bebas Neue'",fat:"'Abril Fatface'",type:"'Special Elite'",marker:"'Permanent Marker'"};
const col=c=>C[c]||c;
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),P=(t,a,b)=>b<=a?(t>=a?1:0):cl((t-a)/(b-a)),lerp=(a,b,p)=>a+(b-a)*p;
const E={lin:x=>x,o3:x=>1-Math.pow(1-x,3),o5:x=>1-Math.pow(1-x,5),i3:x=>x*x*x,io:x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2,back:x=>{const c=2.2;return x<=0?0:x>=1?1:1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)}};
const st=t=>Math.floor(t*12+1e-4)/12;                    // cutouts move at 12 fps (stop-motion feel)
const hsh=(a,b)=>{const x=Math.sin(a*127.1+b*311.7)*43758.5453;return x-Math.floor(x)};
const popf=(s,t0,d)=>s<t0?0:E.back(P(s,t0,t0+d)),slapf=(s,t0,d)=>s<t0?0:1+0.9*(1-E.o5(P(s,t0,t0+d)));
const $=(tag,cls,parent,html)=>{const e=document.createElement(tag);if(cls)e.className=cls;if(html!=null)e.innerHTML=html;if(parent)parent.appendChild(e);return e};
const NS='http://www.w3.org/2000/svg';
function jag(w,h,seed){let p=[],n=0;const R=()=>hsh(seed,n++);
 for(let x=0;x<w;x+=22+R()*18)p.push(`${x.toFixed(0)}px ${(R()*5).toFixed(1)}px`);p.push(`${w}px ${(R()*4).toFixed(1)}px`);
 for(let y=14;y<h;y+=20+R()*18)p.push(`${(w-R()*5).toFixed(1)}px ${y.toFixed(0)}px`);p.push(`${w-R()*3}px ${h}px`);
 for(let x=w-10;x>0;x-=22+R()*18)p.push(`${x.toFixed(0)}px ${(h-R()*5).toFixed(1)}px`);p.push(`${(R()*4).toFixed(1)}px ${h}px`);
 for(let y=h-12;y>0;y-=20+R()*18)p.push(`${(R()*5).toFixed(1)}px ${y.toFixed(0)}px`);return `polygon(${p.join(',')})`}

/* helpers available inside scenes.js */
window.FX={
 grid:(n,cols,x0,y0,dx,dy)=>Array.from({length:n},(_,i)=>[x0+(i%cols)*dx,y0+Math.floor(i/cols)*dy]),
 seq:(n,t0,step)=>Array.from({length:n},(_,i)=>+(t0+i*step).toFixed(3)),
 rnd:(i,k=1)=>hsh(i,k)-.5,
 // ransom-note cut letters: FX.word('INFLATION',{x,y,step,size,t0,stagger}) -> spread into items with ...
 word:(str,o)=>{const lat=/^[\x00-\x7F]*$/.test(str),g=lat||!window.Intl||!Intl.Segmenter?[...str]:[...new Intl.Segmenter(undefined,{granularity:'grapheme'}).segment(str)].map(x=>x.segment),
  f=lat?['fat','cond','type','marker','sans']:['sans','serif','sans','hand','serif'],bg=['wht','red','yel','ink','blue','wht','yel','red','wht'],fg=['ink','#FFF6E8','ink','yel','#FFF6E8','red','ink','#FFF6E8','ink'];
  return g.map((ch,i)=>ch.trim()?({lab:ch,bg:bg[i%9],color:fg[i%9],size:(o.size||146)+(i%3)*(lat?14:6),font:f[i%5],px:16,py:6,pb:2,css:'min-width:60px;line-height:1.1;',x:o.x+i*(o.step||98),y:o.y+(i%2?12:-10),r:(hsh(i,8)-.5)*16,in:['slap',+(o.t0+i*(o.stagger==null?.075:o.stagger)).toFixed(3),.14],wob:.8,over:true}):null).filter(Boolean)},
 count:s=>/^[\x00-\x7F]*$/.test(s)||!window.Intl||!Intl.Segmenter?[...s].length:[...new Intl.Segmenter(undefined,{granularity:'grapheme'}).segment(s)].length,
 C};
const TM=window.TIMINGS||{dur:0,lines:[]},WARN=[];window.WARN=WARN;
const wgt=ch=>/[0-9]/.test(ch)?2.5:/\s|[.,!?;:…'"“”‘’()\-]/.test(ch)?0:(ch.charCodeAt(0)<128?.4:1);
/* L(i) = start of voice line i; L(i,'word') = estimated moment that word is spoken inside line i; L(i,0.5) = halfway; LE(i) = end */
window.L=(i,w)=>{const r=TM.lines[i];if(!r){WARN.push('L('+i+'): there is no voice line '+i);return 0}const [a,b,txt]=r;if(w==null)return a;if(typeof w==='number')return +(a+(b-a)*w).toFixed(2);
 const k=(txt||'').indexOf(w);if(k<0){WARN.push('L('+i+",'"+w+"'): that word is not in line "+i+' ("'+(txt||'').slice(0,40)+'")');return a}
 let pre=0,tot=0;[...txt].forEach((ch,j)=>{const g=wgt(ch);tot+=g;if(j<k)pre+=g});return +(a+(b-a)*(tot?pre/tot:0)).toFixed(2)};
window.LE=i=>{const r=TM.lines[i];return r?r[1]:0};window.DUR=+(TM.dur+.35).toFixed(2);window.NLINES=TM.lines.length;
/* map projection shared by the engine and the templates */
const merc=la=>Math.log(Math.tan(Math.PI/4+la*Math.PI/360));
window.GEO=m=>{const lon=m.lon,lat=m.lat,w=m.w||1500,k=w/((lon[1]-lon[0])*Math.PI/180),h=k*(merc(lat[1])-merc(lat[0])),x0=(m.x==null?960:m.x)-w/2,y0=(m.y==null?540:m.y)-h/2;
 const f=(lo,la)=>[+(x0+(lo-lon[0])*Math.PI/180*k).toFixed(1),+(y0+(merc(lat[1])-merc(la))*k).toFixed(1)];f.w=w;f.h=h;f.k=k;return f};
const LOOKS={collage:{},
 vintage:{C:{cream:'#E4D0A2',graph:'#EADDBE',navy:'#2A2018',yel:'#E0A52C',red:'#A2371F',grn:'#5A6B37',blue:'#3F5E78',mint:'#D5CDA8',kraft:'#C29A5C',wht:'#F7ECD3'},f:'sepia(.4) saturate(.9) contrast(1.04)'},
 news:{C:{cream:'#ECE9E1',graph:'#F4F2EC',navy:'#151515',yel:'#FFE600',red:'#E4261B',grn:'#1F7A4D',blue:'#1F4FA3',mint:'#DEDCD4',kraft:'#C9C5BA',wht:'#FFFFFF'},f:'saturate(.55) contrast(1.12)'},
 lab:{C:{cream:'#DCE8EE',graph:'#E8F1F4',navy:'#0E2233',yel:'#FFC83A',red:'#EF5B3F',grn:'#1FA37A',blue:'#1E78C8',mint:'#CFE6E0',kraft:'#B7CAD6',wht:'#F7FBFD'},f:'saturate(1.05) hue-rotate(-4deg)'},
 pop:{C:{cream:'#FFE9D6',graph:'#FFF4E6',navy:'#2B1B4A',yel:'#FFD400',red:'#FF4F6D',grn:'#16B38A',blue:'#3D7BFF',mint:'#CDEFE3',kraft:'#FFC9A8',wht:'#FFFDF8'},f:'saturate(1.25) contrast(1.03)'}};
let LOOKF='';window.LOOKS=Object.keys(LOOKS);
window.DARK=b=>{const h=col(b||'cream');if(!/^#[0-9a-f]{6}$/i.test(h))return false;const v=parseInt(h.slice(1),16);return (.299*(v>>16)+.587*((v>>8)&255)+.114*(v&255))<95};
window.FILM=spec=>{const lk=LOOKS[spec.look||'collage'];if(!lk)throw new Error('look "'+spec.look+'" is not one of '+Object.keys(LOOKS).join(' '));if(lk.C){Object.assign(C,lk.C);LAB.yel[0]=C.yel;LAB.red[0]=C.red;LAB.grn[0]=C.grn;LAB.blue[0]=C.blue;LAB.wht[0]=C.wht}LOOKF=lk.f||'';if(spec.voice==null)spec.voice=TM.lines.map(r=>[r[0],r[1]]);if(!spec.dur)spec.dur=window.DUR;spec.scenes=(spec.scenes||[]).flat().filter(Boolean).sort((a,b)=>a.at-b.at);window.SPEC=spec;if(spec.fontMap)for(const k in spec.fontMap)FONT[k]="'"+spec.fontMap[k].replace(/'/g,'')+"'"};

let stage,SC=[],SEED=1,EVENTS=[],TEXTS=[],SPRS=[],ALLSPR=[];
const ev=(t,kind,d,S,extra)=>{if(t==null||isNaN(t))return;EVENTS.push(Object.assign({t:+(+t).toFixed(3),kind,x:d.x==null?960:d.x,big:(d.w||0)>=420||(d.size||0)>=110,scene:S.i,spr:d.spr||null,txt:(d.lab!=null||d.txt!=null)?String(d.lab!=null?d.lab:d.txt).replace(/<[^>]+>/g,''):null},extra||{}))};

function mkLab(world,html,d){const el=$('div','lab',world),i=$('div','labi',el,html),sty=LAB[d.style||'yel']||LAB.yel;
 const py=d.py==null?10:d.py,pb=d.pb==null?(d.py==null?4:d.py):d.pb,px=d.px==null?34:d.px;
 i.style.cssText+=`;background:${col(d.bg||sty[0])};color:${col(d.color||sty[1])};font-size:${d.size||60}px;padding:${py}px ${px}px ${pb}px;font-family:${FONT[d.font]||d.font||FONT.sans};font-weight:${d.weight||(d.font==='serif'?900:800)};`+(d.fw?`width:${d.fw}px;`:'')+(d.css||'');
 if(d.fit&&i.offsetWidth>d.fit){const fs=Math.max(30,Math.floor((d.size||60)*d.fit/i.offsetWidth));i.style.fontSize=fs+'px';d.size=fs}
 const W=i.offsetWidth,H=i.offsetHeight;i.style.clipPath=jag(W,H,SEED++*3.7);return {el,inner:i,W,H}}
function mkTxt(world,html,d){const el=$('div','t',world,html);
 el.style.cssText+=`;font-family:${FONT[d.font]||d.font||FONT.sans};font-weight:${d.weight||(d.font==='serif'?900:800)};font-size:${d.size||60}px;color:${col(d.color||'ink')};`+(d.shadow?`text-shadow:${Math.round((d.size||60)*.045)}px ${Math.round((d.size||60)*.055)}px 0 ${col(d.shadow)};`:'')+(d.fw?`width:${d.fw}px;`:'')+(d.css||'');
 if(d.fit&&el.offsetWidth>d.fit){const fs=Math.max(30,Math.floor((d.size||60)*d.fit/el.offsetWidth));el.style.fontSize=fs+'px';d.size=fs}
 return {el,inner:el,W:el.offsetWidth,H:el.offsetHeight}}
/* torn paper panel, halftone disc, map sheet */
function mkPaper(world,d){const [w,h]=d.paper,el=$('div','lab',world),i=$('div','',el);i.style.cssText=`width:${w}px;height:${h}px;background:${col(d.color||'wht')};clip-path:${jag(w,h,SEED++*5.1)};`+(d.css||'');
 if(d.grow)el.style.transformOrigin='50% 100%';return {el,inner:i,W:w,H:h,isPaper:1}}
function mkDots(world,d){const r=d.dots,el=$('div','box',world);el.style.cssText+=`;display:block;width:${2*r}px;height:${2*r}px;border-radius:50%;opacity:${d.op==null?.5:d.op};background:radial-gradient(${col(d.color||'ink')} 34%,transparent 37%) 0 0/${d.cell||18}px ${d.cell||18}px;-webkit-mask-image:radial-gradient(circle,#000 35%,transparent 70%);mask-image:radial-gradient(circle,#000 35%,transparent 70%)`;return {el,W:2*r,H:2*r,isDots:1}}
function mkMap(world,d){const m=d.map,g=window.GEO(Object.assign({},m,{x:0,y:0,w:d.w||m.w||1500})),W=g.w,H=g.h,el=$('div','lab',world),i=$('div','',el);
 i.style.cssText=`position:relative;width:${W}px;height:${H}px;background:${col(d.sea||'#2F6F98')};clip-path:${jag(W,H,SEED++*2.3)};overflow:hidden`;
 const lo0=m.lon[0]-3,lo1=m.lon[1]+3,la0=m.lat[0]-3,la1=m.lat[1]+3;let dd='';
 for(const r of window.LAND||[]){let x=r[0],y=r[1],pts=[[x,y]],a=x,b=x,c=y,e=y;for(let k=2;k<r.length;k+=2){x+=r[k];y+=r[k+1];pts.push([x,y]);if(x<a)a=x;if(x>b)b=x;if(y<c)c=y;if(y>e)e=y}
  if(b/50<lo0||a/50>lo1||e/50<la0||c/50>la1)continue;if(pts.length<12&&(b-a)*(e-c)/2500*g.k*g.k/3283<40)continue;
  dd+='M'+pts.map(p=>{const q=g(p[0]/50,Math.max(-84,Math.min(84,p[1]/50)));return (q[0]+W/2).toFixed(1)+' '+(q[1]+H/2).toFixed(1)}).join('L')+'Z'}
 i.innerHTML=`<svg width="${W}" height="${H}" style="position:absolute;left:0;top:0"><defs><pattern id="mp${SEED}" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(35)"><circle cx="4.5" cy="4.5" r="1.5" fill="rgba(60,40,10,.16)"/></pattern></defs>
  <path d="${dd}" transform="translate(9,11)" fill="rgba(0,0,0,.28)"/><path d="${dd}" fill="none" stroke="#FBF8F0" stroke-width="11" stroke-linejoin="round"/><path d="${dd}" fill="${col(d.land||'#E6D7B4')}"/><path d="${dd}" fill="url(#mp${SEED})"/><path d="${dd}" fill="none" stroke="rgba(90,70,30,.55)" stroke-width="1.6"/></svg>`;
 return {el,inner:i,W,H,isMap:1}}
function mkSpr(world,d){const m=window.ASSETS[d.spr];if(!m)throw new Error('unknown sprite "'+d.spr+'" - see the sprite list in SKILL.md or add it to my_assets.js and run cv.py bake');
 const w=d.w||m.w,k=w/m.w,W=(m.w+2*m.pad)*k,H=(m.h+2*m.pad)*k,el=$('div','sp',world);el.style.width=W+'px';el.style.height=H+'px';
 const sh=$('img','',el);sh.src=`assets/${d.spr}_sh.png`;const im=$('img','',el);im.src=`assets/${d.spr}.png`;if(LOOKF)im.style.filter=LOOKF;return {el,sh,W,H}}
function mkShape(world,d){const [w,h]=d.box||[200,200],el=$('div','lab',world);el.innerHTML=`<svg width="${w}" height="${h}" viewBox="0 0 ${w} ${h}" style="display:block;overflow:visible">${d.shape}</svg>`;if(d.pivot)el.style.transformOrigin=d.pivot;return {el,W:w,H:h,isShape:1}}
function mkSvg(world){const s=document.createElementNS(NS,'svg');s.setAttribute('class','ink');world.appendChild(s);return s}
function mkInk(world,d){const svg=mkSvg(world);let dd=d.ink.trim();
 const mk=x=>{const p=document.createElementNS(NS,'path');p.setAttribute('d',x);p.setAttribute('fill',d.fill?col(d.fill):'none');p.setAttribute('stroke',d.fill&&!d.color?'none':col(d.color||'ink'));p.setAttribute('stroke-width',d.w||9);
  p.setAttribute('stroke-linecap','round');p.setAttribute('stroke-linejoin','round');p.setAttribute('pathLength','1');p.setAttribute('stroke-dasharray',d.dash||'1 1');if(d.op)p.setAttribute('opacity',d.op);svg.appendChild(p);p._len=p.getTotalLength();return p};
 let parts=(d.dash||d.fill?[dd]:dd.split(/(?=M)/).filter(x=>x.trim())).map(mk);
 if(d.arrow){const last=parts[parts.length-1],L=last._len,a=last.getPointAtLength(L),b=last.getPointAtLength(Math.max(0,L-12)),ang=Math.atan2(a.y-b.y,a.x-b.x),h=d.head||Math.max(20,(d.w||9)*2.6);
  parts.push(mk(`M${a.x+Math.cos(ang+2.6)*h} ${a.y+Math.sin(ang+2.6)*h} L${a.x} ${a.y} L${a.x+Math.cos(ang-2.6)*h} ${a.y+Math.sin(ang-2.6)*h}`))}
 return {svg,parts,tot:parts.reduce((s,p)=>s+p._len,0),isInk:1}}
function drawInk(R,pr){if(pr<=0){R.svg.style.display='none';return}R.svg.style.display='block';if(R.def.dash||R.def.fill){return}
 let acc=0;for(const q of R.parts){const lp=cl((pr*R.tot-acc)/q._len);q.style.display=lp<=0?'none':'block';q.setAttribute('stroke-dashoffset',(1-lp).toFixed(4));acc+=q._len}}

function buildItem(S,d,idx){const world=d.hud?S.hud:S.world;let R;d._i=idx;
 if(d.lab!=null)d.lab=String(d.lab).replace(/\n/g,'<br>');if(d.txt!=null)d.txt=String(d.txt).replace(/\n/g,'<br>');
 const text=d.lab!=null||d.txt!=null;
 if(d.spr){R=mkSpr(world,d)}
 else if(d.lab!=null){R=mkLab(world,String(d.lab).replace('{v}',d.count?d.count[3]:''),d)}
 else if(d.txt!=null){R=mkTxt(world,String(d.txt).replace('{v}',d.count?d.count[3]:''),d)}
 else if(d.ink){R=mkInk(world,d)}
 else if(d.shape){R=mkShape(world,d)}
 else if(d.paper){R=mkPaper(world,d)}
 else if(d.dots){R=mkDots(world,d)}
 else if(d.map){R=mkMap(world,d)}
 else if(d.ring){const svg=mkSvg(world),c=document.createElementNS(NS,'circle');c.setAttribute('r',d.ring);c.setAttribute('fill','none');c.setAttribute('stroke',col(d.color||'grey'));c.setAttribute('stroke-width',d.w||5);c.setAttribute('stroke-dasharray',d.dash||'14 12');svg.appendChild(c);R={el:svg,ring:c,W:0,H:0,isRing:1}}
 else if(d.hl){const el=$('div','box',world);el.style.cssText+=`;background:${col(d.color||'yel')};mix-blend-mode:multiply;width:${d.hl[0]}px;height:${d.hl[1]}px;border-radius:6px 14px 8px 12px;transform-origin:0 50%`;R={el,isHl:1}}
 else if(d.rays){const svg=mkSvg(world);for(let i=0;i<18;i++){const a=i/18*6.283,p=document.createElementNS(NS,'path');p.setAttribute('d',`M${960+Math.cos(a)*330} ${540+Math.sin(a)*250} L${960+Math.cos(a)*1700} ${540+Math.sin(a)*1700}`);p.setAttribute('stroke',col(d.color||'#B92F1D'));p.setAttribute('stroke-width',i%2?46:20);p.setAttribute('stroke-linecap','round');svg.appendChild(p)}R={el:svg,isRays:1}}
 else if(d.confetti){const cc=[C.red,C.yel,C.grn,C.blue,C.wht,C.ink],bits=[];for(let i=0;i<(d.confetti[3]||34);i++){const e=$('div','box',world);e.style.cssText+=`;width:${16+hsh(i,1)*18}px;height:${10+hsh(i,2)*12}px;background:${cc[i%6]}`;bits.push(e)}R={bits,isConf:1}}
 else throw new Error('item '+idx+' in scene '+S.i+' has no type (spr/lab/txt/ink/paper/shape/dots/map/ring/hl/rays/confetti)');
 R.def=d;R.S=S;R.text=text;R.name=d.id||(text?String(d.lab!=null?d.lab:d.txt).replace(/<[^>]+>/g,'').slice(0,18):(d.spr||'item'))+'@'+S.i;
 if(text)TEXTS.push(R);if(d.spr){ALLSPR.push(R);if(!d.deco)SPRS.push(R)}
 // events (for audio cues + coverage lint)
 if(d.in)ev(d.in[1],d.in[0],d,S);else if(R.isInk&&d.draw)ev(d.draw[0],'draw',d,S,{dur:d.draw[1]-d.draw[0]});
 if(d.out)ev(d.out[1],'out_'+d.out[0],d,S);
 for(const k of d.keys||[])ev(k[0],'move',d,S,{dur:k[1]-k[0]});
 if(d.along&&d.travel)ev(d.travel[0],'move',d,S,{dur:d.travel[1]-d.travel[0]});if(d.grow)ev(d.grow[0],'rise',d,S);
 if(d.flipIn!=null)ev(d.flipIn,'flip',d,S);if(d.flipOut!=null)ev(d.flipOut,'flipout',d,S);
 for(const q of d.says||[])ev(q[0],'say',d,S);
 if(d.count)ev(d.count[0],'count',d,S,{dur:d.count[1]-d.count[0]});
 for(const b of d.bump||[])ev(b,'bump',d,S);
 if(d.hl&&d.draw)ev(d.draw[0],'draw',d,S,{dur:.3});
 if(d.confetti)ev(d.confetti[0],'confetti',d,S);
 if(d.follow&&typeof d.follow!=='string'&&d.follow[1]!=null)ev(d.follow[1],'grab',d,S);
 return R}

function evalItem(R,t,s,memo){const d=R.def;if(memo[d._i])return memo[d._i];
 let c={x:d.x||0,y:d.y||0,r:d.r||0,sc:d.sc==null?1:d.sc,sx:d.flipX?-1:1,o:1,lift:d.lift||0};
 const inn=d.in,out=d.out;
 if(inn){const k=inn[0],t0=inn[1],du=inn[2];
  if(s<t0)c.o=0;
  else if(k==='pop')c.sc*=popf(s,t0,du||.3);
  else if(k==='slap'){const v=slapf(s,t0,du||.2);c.sc*=v;c.lift+=(v-1)*40}
  else if(k==='fade')c.o*=P(s,t0,t0+(du||.25));
  else if(k==='from'){const f=d.from||[2200,1300,40],p=E.o3(P(s,t0,t0+(du||.3)));c.x=lerp(f[0],c.x,p);c.y=lerp(f[1],c.y,p);c.r=lerp(f[2]==null?c.r:f[2],c.r,p);c.lift+=(1-p)*40}
  else if(k==='rise'){c.y=lerp(c.y+(d.riseBy||950),c.y,E.back(P(s,t0,t0+(du||.42))))}}
 for(const k of d.keys||[]){if(s<k[0])continue;const p=(E[k[3]]||E.io)(P(s,k[0],k[1])),v=k[2];
  for(const a in v){if(a==='arc')c.y-=Math.sin(p*Math.PI)*v.arc;else if(a==='lift')c.lift+=v.lift*Math.sin(p*Math.PI);else c[a]=lerp(c[a],v[a],p)}}
 if(d.along&&d.travel){const A=d.along;if(!d._al){let acc=[0];for(let j=1;j<A.length;j++)acc.push(acc[j-1]+Math.hypot(A[j][0]-A[j-1][0],A[j][1]-A[j-1][1]));d._al=acc}
  const acc=d._al,pp=(E[d.travel[2]]||E.io)(P(s,d.travel[0],d.travel[1]))*acc[acc.length-1];let j=1;while(j<acc.length-1&&acc[j]<pp)j++;const q=acc[j]>acc[j-1]?(pp-acc[j-1])/(acc[j]-acc[j-1]):0;
  c.x=lerp(A[j-1][0],A[j][0],q)+(d.dx||0);c.y=lerp(A[j-1][1],A[j][1],q)+(d.dy||0);if(d.face&&A[j][0]<A[j-1][0])c.sx=-c.sx;if(pp>0&&pp<acc[acc.length-1])c.y+=Math.sin(s*9)*5}
 if(d.grow){c.sy=E.o3(P(s,d.grow[0],d.grow[1]));if(c.sy<=0)c.o=0}
 if(d.flipIn!=null||d.flipOut!=null){const fi=d.flipIn==null?-1e9:d.flipIn,fo=d.flipOut==null?1e9:d.flipOut;let f;
  if(d.flipIn!=null&&(d.flipOut==null||fi<fo)){f=s<fi?0:(s>=fo?1-P(s,fo,fo+.12):E.back(P(s,fi,fi+.2)))}   // hidden -> in -> (out)
  else{f=s<fo?1:(s>=fi?E.back(P(s,fi,fi+.2)):1-P(s,fo,fo+.12))}                                           // visible -> out -> (in)
  c.sx*=f;if(f<=0)c.o=0}
 if(d.follow){const fid=typeof d.follow==='string'?d.follow:d.follow[0],f0=typeof d.follow==='string'?-1e9:d.follow[1],f1=typeof d.follow==='string'||d.follow[2]==null?1e9:d.follow[2];
  if(s>=f0&&s<f1){const T=R.S.byId[fid];if(!T)throw new Error('follow: no item with id "'+fid+'" in scene '+R.S.i);const q=evalItem(T,t,s,memo),a=q.r*Math.PI/180,dx=(d.dx||0)*q.sc,dy=(d.dy||0)*q.sc;
   c.x=q.x+dx*Math.cos(a)-dy*Math.sin(a);c.y=q.y+dx*Math.sin(a)+dy*Math.cos(a);
   if(typeof d.follow==='string'){c.r=q.r+(d.r||0);c.sc=(d.sc==null?1:d.sc)*q.sc;c.sx=q.sx<0?-1:1;if(Math.abs(q.sx)<.5)c.o=0;c.o*=q.o;c._nowob=1}else{c.lift=30}}}
 if(out){const k=out[0],t0=out[1],du=out[2];if(s>=t0){
  if(k==='pop')c.sc*=1-P(s,t0,t0+(du||.15));else if(k==='cut')c.o=0;else if(k==='fade')c.o*=1-P(s,t0,t0+(du||.25));
  else if(k==='to'){const to=d.to||[c.x,-700],p=E.i3(P(s,t0,t0+(du||.3)));c.x=lerp(c.x,to[0],p);c.y=lerp(c.y,to[1],p);if(p>=1)c.o=0}
  else if(k==='fly'){const p=P(s,t0,t0+(du||.55)),dir=out[3]||1;c.x+=dir*(80+p*520);c.y+=-E.o3(p)*520+p*p*380;c.r+=dir*p*150;c.sc*=1-p*.35;c.o*=1-p*p;if(p>=1)c.o=0}}}
 if(d.bump){let tb=-1;for(const b of d.bump)if(b<=s)tb=b;if(tb>=0)c.sc*=1+.14*Math.max(0,1-(s-tb)/.18)}
 if(d.shake&&s>=d.shake[0]&&s<d.shake[1])c.x+=Math.sin(s*60)*(d.shake[2]||10);
 if(d.bounce&&s>=d.bounce[0]){const q=s-d.bounce[0];c.y-=Math.abs(Math.sin(q*7.5))*(d.bounce[2]||46)*Math.max(0,1-q/(d.bounce[1]||1.3))}
 if(d.pulse&&c.o>0)c.sc*=1+.06*Math.sin(s*12);
 if(d.float){const f=d.float,w=6.2832/(f[2]||4),ph=f[3]==null?d._i*1.7:f[3];c.x+=(f[0]||0)*Math.sin(s*w+ph);c.y+=(f[1]||0)*Math.cos(s*w*.8+ph)}
 if(d.sway){c.r+=d.sway[0]*Math.sin(s*6.2832/(d.sway[1]||3)+d._i)}
 if(Array.isArray(d.spin)){const q=d.spin,t0=q[1]==null?R.S.a:q[1],t1=q[2]==null?1e9:q[2];c.r+=q[0]*(Math.min(Math.max(s,t0),t1)-t0)}
 const wa=d.wob==null?.5:d.wob;if(wa&&!c._nowob){const k=Math.floor(t*6+1e-4),sd=d._i*17.3+R.S.i*3.1;c.x+=(hsh(sd,k)-.5)*2.4*wa;c.y+=(hsh(sd+7,k)-.5)*2.4*wa;c.r+=(hsh(sd+13,k)-.5)*.8*wa}
 memo[d._i]=c;return c}

function place(R,c){const el=R.el;if(c.o<=.001||c.sc<=.001||Math.abs(c.sx)<=.001){el.style.display='none';R.vis=0;return}
 R.vis=1;el.style.display='block';el.style.opacity=c.o;
 el.style.transform=`translate(${(c.x-R.W/2).toFixed(2)}px,${(c.y-R.H/2).toFixed(2)}px) rotate(${c.r.toFixed(2)}deg) scale(${(c.sc*c.sx).toFixed(4)},${(c.sc*(c.sy==null?1:c.sy)).toFixed(4)})`;
 if(R.sh){const dd=8+c.lift,rr=-c.r*Math.PI/180,ox=dd*.6*(c.sx<0?-1:1),oy=dd;R.sh.style.transform=`translate(${((ox*Math.cos(rr)-oy*Math.sin(rr))/c.sc).toFixed(2)}px,${((ox*Math.sin(rr)+oy*Math.cos(rr))/c.sc).toFixed(2)}px)`;R.sh.style.opacity=cl(1-c.lift/90,.45,1)}}

function drawItem(R,t,s,memo){const d=R.def;
 if(R.isInk){let pr=d.draw?(E[d.ease]||E.lin)(P(t,d.draw[0],d.draw[1])):1;if(d.erase!=null&&s>=d.erase)pr=0;if(d.fill&&d.draw)R.svg.style.opacity=pr;drawInk(R,pr);return}
 if(R.isRays){R.el.style.display='block';R.el.style.transform=`rotate(${Math.floor(s*6)*4}deg)`;R.el.style.transformOrigin='960px 540px';return}
 if(R.isConf){const [t0,x0,x1]=d.confetti;R.bits.forEach((e,i)=>{const tt=t0+hsh(i,3)*.35,p=(s-tt)/1.5;if(p<=0){e.style.display='none';return}const x=x0+hsh(i,4)*(x1-x0),y=-60+p*1300*(.6+hsh(i,6)*.6);e.style.display='block';e.style.transform=`translate(${x+Math.sin(p*9+i)*40}px,${y}px) rotate(${p*500*(hsh(i,7)-.5)}deg)`});return}
 if(R.isHl){const pr=d.draw?E.o3(P(t,d.draw[0],d.draw[1])):1;if(pr<=0||(d.erase!=null&&s>=d.erase)){R.el.style.display='none';return}R.el.style.display='block';R.el.style.transform=`translate(${d.x}px,${d.y-d.hl[1]/2}px) rotate(${d.r||0}deg) scaleX(${pr})`;return}
 const c=evalItem(R,t,s,memo);
 if(R.isRing){if(c.o<=.001||c.sc<=.001){R.el.style.display='none';return}R.el.style.display='block';R.ring.setAttribute('cx',c.x);R.ring.setAttribute('cy',c.y);R.ring.setAttribute('transform',d.spin?`rotate(${Math.floor(s*6)*6} ${c.x} ${c.y})`:'');return}
 if(R.text){let html=null;
  if(d.says){let v=null;for(const q of d.says)if(q[0]<=s)v=q[1];html=v==null?String(d.lab!=null?d.lab:d.txt):v}
  if(d.count){const [t0,t1,a,b,step]=d.count,v=Math.round(lerp(a,b,E.io(P(s,t0,t1)))/(step||1))*(step||1);html=String(d.lab!=null?d.lab:d.txt).replace('{v}',v);if(d.doneColor)R.inner.style.color=s>=t1?col(d.doneColor):''}
  if(html!=null&&R.inner._v!==html){R.inner.innerHTML=html;R.inner._v=html}}
 place(R,c)}

function cam(S,t){const K=S.def.cam||[[S.a,960,540,1]];let i=0;while(i<K.length-1&&t>=K[i+1][0])i++;const a=K[i],b=K[Math.min(i+1,K.length-1)],p=a===b?0:E.io(P(t,a[0],b[0]));
 let cx=lerp(a[1],b[1],p),cy=lerp(a[2],b[2],p),z=lerp(a[3],b[3],p);
 if(S.def.punch){const q=P(st(t),S.a,S.a+.32);z*=1+.3*(1-E.o5(q));const sh=(1-q)*26;cx+=(hsh(st(t),9)-.5)*sh;cy+=(hsh(st(t),5)-.5)*sh*.6}
 if(S.def.creep)z*=1+S.def.creep*P(t,S.a,S.b);
 cx+=5*Math.sin(t*.83)+3*Math.sin(t*2.1);cy+=4*Math.sin(t*1.07+1.3);const r=.18*Math.sin(t*.6);S.z=z;
 S.world.style.transform=`translate(960px,540px) rotate(${r.toFixed(3)}deg) scale(${z.toFixed(4)}) translate(${(-cx).toFixed(2)}px,${(-cy).toFixed(2)}px)`}

function build(){const sp=window.SPEC;if(!sp||!sp.scenes)throw new Error('scenes.js must call FILM({dur,voice,scenes:[...]})');
 sp.scenes.forEach((sd,i)=>{const nx=sp.scenes[i+1],a=sd.at,b=nx?nx.at:sp.dur,bg=col(sd.board||'cream');
  const el=$('div','scene',stage);el.style.background=bg;el.style.display='block';el.style.zIndex=i+1;const world=$('div','world',el);
  const bgc=$('div','paper',world);bgc.style.background=bg;bgc.style.mixBlendMode='normal';
  if(sd.grid||sd.board==='graph')$('div','gridp',world);$('div','paper',world);
  if(sd.glow){const g=$('div','box',world),q=sd.glow;g.style.cssText+=`;display:block;left:-900px;top:-700px;width:5200px;height:2500px;background:radial-gradient(ellipse ${q[2]||620}px ${q[3]||480}px at ${q[0]+900}px ${q[1]+700}px,rgba(255,236,190,.32),rgba(255,236,190,0) 100%)`}
  if(sd.ground){const g=$('div','box',world);g.style.cssText+=`;display:block;left:-900px;top:${sd.ground}px;width:5200px;height:900px;background:#3B3A36;clip-path:`+jag(5200,900,77)}
  const hud=$('div','world',el);hud.style.zIndex=5;
  const S={el,world,hud,a,b,i,def:sd,tr:sd.enter&&sd.enter!=='cut'?sd.enter:null,items:[],byId:{}};
  EVENTS.push({t:a,kind:'scene_'+(sd.enter||'cut'),x:960,scene:i,big:true});
  for(const q of sd.sfx||[])EVENTS.push({t:q[0],kind:'sfx_'+q[1],x:q[2]==null?960:q[2],scene:i});
  (sd.cam||[]).forEach((k,j,K)=>{const n=K[j+1];if(n&&(Math.abs(n[1]-k[1])>60||Math.abs(n[2]-k[2])>60||Math.abs(n[3]/k[3]-1)>.06))EVENTS.push({t:+k[0].toFixed(3),kind:'cam',x:960,scene:i,dur:n[0]-k[0]})});
  (sd.items||[]).forEach((d,k)=>{const R=buildItem(S,d,k);S.items.push(R);if(d.id)S.byId[d.id]=R});SC.push(S)});
 EVENTS.sort((p,q)=>p.t-q.t)}

const grain=$('div'),vig=$('div');grain.id='grain';vig.id='vig';
function renderAt(t){for(let i=0;i<SC.length;i++){const S=SC[i],nx=SC[i+1],end=nx&&nx.tr?nx.a+.3:S.b;
  if(t>=S.a&&t<end){S.el.style.display='block';S.on=1;
   if(S.tr){const p=1-E.o5(P(st(t),S.a,S.a+.3));S.el.style.transform=S.tr==='left'?`translateX(${p*1960}px) rotate(${p*2}deg)`:S.tr==='right'?`translateX(${-p*1960}px) rotate(${-p*2}deg)`:S.tr==='down'?`translateY(${-p*1120}px) rotate(${p*1.5}deg)`:S.tr==='zoom'?`scale(${1+p*.9}) rotate(${p*5}deg)`:`translateY(${p*1120}px) rotate(${-p*1.5}deg)`;if(S.tr==='zoom')S.el.style.opacity=1-p*p;S.moving=p>0.002}
   const tt=Math.min(t,S.b),s=st(tt),memo={};cam(S,tt);for(const R of S.items)drawItem(R,tt,s,memo)}
  else{S.el.style.display='none';S.on=0}}
 const k=Math.floor(t*12);grain.style.transform=`translate(${(hsh(k,1)*36).toFixed(0)}px,${(hsh(k,2)*36).toFixed(0)}px)`;return true}

/* lint: text that is cropped by the frame, overlapping other text, or too small to read on a phone */
function lintAt(t){renderAt(t);const out=[],vis=[];const s=st(t);
 for(const R of TEXTS){const S=R.S;if(!S.on||!R.vis||S.moving||t>=S.b)continue;const d=R.def;
  if(d.in&&s<d.in[1]+.34)continue;if(d.out&&s>=d.out[1]-.02)continue;if(d.bleed)continue;
  const b=R.el.getBoundingClientRect(),m=6;
  const vw=Math.max(0,Math.min(b.right,1920)-Math.max(b.left,0)),vh=Math.max(0,Math.min(b.bottom,1080)-Math.max(b.top,0)),frac=b.width*b.height>0?vw*vh/(b.width*b.height):0;
  if(frac<.15)continue;                                   // the camera has moved on from it: fine
  if(b.left<-m||b.right>1920+m||b.top<-m||b.bottom>1080+m)out.push([R.name,'crop',Math.round(Math.max(-b.left,b.right-1920,-b.top,b.bottom-1080))]);
  const fs=(d.size||60)*S.z*(evalScale(R,t,s));if(fs<30)out.push([R.name,'tiny',Math.round(fs)]);
  if(!d.over)vis.push([R,b])}
 for(let i=0;i<vis.length;i++)for(let j=i+1;j<vis.length;j++){const a=vis[i][1],b=vis[j][1],w=Math.min(a.right,b.right)-Math.max(a.left,b.left),h=Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top);
  if(w>0&&h>0&&w*h>.3*Math.min(a.width*a.height,b.width*b.height))out.push([vis[i][0].name+' x '+vis[j][0].name,'overlap',Math.round(100*w*h/Math.min(a.width*a.height,b.width*b.height))])}
 return out}
/* review: the stricter per-frame lint used by cv.py review (24 fps). Adds label-on-sprite, edge margin and blank-frame checks.
   Skips moments when the camera or the item is still moving (only settled frames are judged). */
function camMoving(S,t){const K=S.def.cam||[];for(let i=0;i<K.length-1;i++){const a=K[i],b=K[i+1];if(t>=a[0]-.05&&t<b[0]+.2&&(a[1]!==b[1]||a[2]!==b[2]||a[3]!==b[3]))return 1}return S.def.punch&&t<S.a+.4?1:0}
function itemMoving(d,t){for(const k of d.keys||[])if(t>=k[0]-.05&&t<k[1]+.15)return 1;if(d.flipIn!=null&&Math.abs(t-d.flipIn)<.4)return 1;if(d.flipOut!=null&&Math.abs(t-d.flipOut)<.4)return 1;return 0}
function reviewAt(t){const out=lintAt(t),s=st(t);let shown=0;const labs=[],sprs=[];
 const live=R=>{const S=R.S;if(!S.on||!R.vis||S.moving||t>=S.b)return 0;const d=R.def;if(d.in&&s<d.in[1]+.34)return 0;if(d.out&&s>=d.out[1]-.3)return 0;if(itemMoving(d,t))return 0;return 1};
 for(const R of TEXTS){if(!R.S.on||!R.vis||t>=R.S.b)continue;shown++;if(!live(R)||R.def.bleed||camMoving(R.S,t))continue;const b=R.el.getBoundingClientRect();
  if(b.right<0||b.left>1920||b.bottom<0||b.top>1080)continue;
  const m=Math.min(b.left,1920-b.right,b.top,1080-b.bottom);if(m>-6&&m<24)out.push([R.name,'margin',Math.round(m)]);
  if(!R.def.follow&&!R.def.over&&(R.def.size||60)<110)labs.push([R,b])}
 for(const R of SPRS){if(!R.S.on||!R.vis||t>=R.S.b)continue;shown++;if(!live(R)||R.def.follow||camMoving(R.S,t))continue;const b=R.el.getBoundingClientRect();if(b.right<0||b.left>1920||b.bottom<0||b.top>1080)continue;if(!R.def.over)sprs.push([R,b])}
 for(const [L,a] of labs)for(const [P,b] of sprs){const w=Math.min(a.right,b.right)-Math.max(a.left,b.left),h=Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top);
  if(w>0&&h>0&&w*h>.45*b.width*b.height)out.push([L.name+' on '+P.name,'covers',Math.round(100*w*h/(b.width*b.height))])}
 if(!shown)for(const S of SC)if(S.on&&t<S.b)for(const R of S.items)if(R.vis&&(R.def.map||(R.def.paper&&R.def.in&&s<R.def.in[1]+(R.def.in[2]||.3)+.15)))shown++;
 if(!shown)out.push(['frame','blank',0]);return out}
window.reviewAt=reviewAt;
window.densityAt=t=>{renderAt(t);let n=0;for(const R of ALLSPR){if(R.S.on&&R.vis&&t<R.S.b){const b=R.el.getBoundingClientRect();if(b.right>40&&b.left<1880&&b.bottom>40&&b.top<1040)n++}}for(const S of SC)if(S.on&&t<S.b){if(S.def._typo)n+=9;for(const R of S.items)if(R.vis&&(R.def.map||R.isShape))n+=R.def.map?9:1}return n};
window.visibleAt=t=>{renderAt(t);const v=[];for(const R of SPRS){if(R.S.on&&R.vis&&t<R.S.b){const b=R.el.getBoundingClientRect();if(b.right>0&&b.left<1920&&b.bottom>0&&b.top<1080)v.push(R.def.spr)}}for(const R of TEXTS){if(R.S.on&&R.vis&&t<R.S.b){const b=R.el.getBoundingClientRect();if(b.right>0&&b.left<1920&&b.bottom>0&&b.top<1080)v.push('"'+R.el.textContent.trim().slice(0,24)+'"')}}return v};
function evalScale(R,t,s){const c=evalItem(R,t,s,{});return c.sc}

window.renderAt=renderAt;window.lintAt=lintAt;
window.addEventListener('DOMContentLoaded',async()=>{stage=document.getElementById('stage');
 try{for(const f in FONT){const w=f==='serif'?'900 ':f==='sans'?'800 ':'';await document.fonts.load(`${w}40px ${FONT[f]}`,'அபண ₹A1?')}
  await document.fonts.load(`600 40px ${FONT.sans}`,'அ ₹A');
  for(const f of (window.SPEC&&window.SPEC.fonts)||[]){for(const w of ['400 ','700 ','800 ','900 '])await document.fonts.load(`${w}40px '${f}'`,(window.SPEC.sample||'A')+' ₹1?').catch(()=>{})}
  await document.fonts.ready;
  build();stage.appendChild(vig);stage.appendChild(grain);vig.style.zIndex=900;grain.style.zIndex=901;
  await Promise.all([...document.images].map(im=>im.decode?im.decode().catch(()=>{}):0));
  const sp=window.SPEC;window.META={dur:sp.dur,voice:sp.voice||[],scenes:SC.map(S=>{const K=S.def.cam||[[0,960,540,1]],xs=K.map(k=>k[1]),zs=K.map(k=>k[3]);return {a:S.a,b:S.b,mood:S.def.mood||'bright',enter:S.def.enter||'cut',pan:Math.max(...xs)-Math.min(...xs),zoom:Math.max(...zs)/Math.min(...zs)}}),events:EVENTS,finalHit:sp.finalHit||null};
  renderAt(0);window.READY=true}catch(e){window.BUILD_ERROR=String(e&&e.message||e);window.READY=true}});
})();
