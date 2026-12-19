/* Sprite library (vector). cv.py bakes the ones a film uses into paper cut-outs. Add your own in my_assets.js, same A(name,w,h,svg) call. */
function rng(seed){let s=seed>>>0;return()=>{s=(s*1664525+1013904223)>>>0;return s/4294967296}}
const OUT={};
function A(name,w,h,inner,opt){OUT[name]={w,h,nb:!!(opt&&opt.border===false)};const d=document.createElement('div');d.className='a';d.id=name;d.style.display='none';
 d.innerHTML=`<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}">${inner}</svg>`;document.body.appendChild(d)}

/* ---------- NOTES ---------- */
function note(name,w,h,c1,c2,ink,num,word){
 let waves='';for(let i=0;i<7;i++){let y=22+i*(h-44)/6,p=`M14 ${y}`;for(let x=14;x<=w-14;x+=12)p+=` L${x} ${(y+Math.sin(x/17+i)*5).toFixed(1)}`;waves+=`<path d="${p}" fill="none" stroke="${ink}" stroke-width="1.2" opacity=".28"/>`}
 let ros='';for(let i=0;i<18;i++){ros+=`<ellipse cx="${h/2+8}" cy="${h/2}" rx="${h*0.33}" ry="${h*0.12}" fill="none" stroke="${ink}" stroke-width="1" opacity=".45" transform="rotate(${i*10} ${h/2+8} ${h/2})"/>`}
 A(name,w,h,`<defs><linearGradient id="g${name}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="${c1}"/><stop offset=".55" stop-color="${c2}"/><stop offset="1" stop-color="${c1}"/></linearGradient></defs>
 <rect x="0" y="0" width="${w}" height="${h}" rx="5" fill="url(#g${name})"/>
 <rect x="9" y="9" width="${w-18}" height="${h-18}" fill="none" stroke="${ink}" stroke-width="2.5"/>
 <rect x="14" y="14" width="${w-28}" height="${h-28}" fill="none" stroke="${ink}" stroke-width="1" opacity=".6"/>
 ${waves}${ros}
 <circle cx="${h/2+8}" cy="${h/2}" r="${h*0.27}" fill="#F6F1E6" stroke="${ink}" stroke-width="3"/>
 <text x="${h/2+8}" y="${h/2+h*0.14}" text-anchor="middle" font-size="${h*0.42}" font-weight="800" fill="${ink}">₹</text>
 <text x="${w-26}" y="${h*0.63}" text-anchor="end" font-size="${h*0.5}" font-weight="800" fill="${ink}" font-family="Anek Tamil" letter-spacing="-2">${num}</text>
 <text x="${w-28}" y="${h*0.84}" text-anchor="end" font-size="${h*0.115}" font-weight="600" fill="${ink}">${word}</text>
 <text x="${h+26}" y="${h*0.27}" font-size="${h*0.13}" font-weight="800" fill="${ink}">₹${num}</text>
 <rect x="${w*0.44}" y="${h*0.3}" width="${w*0.035}" height="${h*0.4}" fill="${ink}" opacity=".35"/>`)}
note('note100',360,170,'#CDBDE8','#A892D2','#4A2F82','100','நூறு ரூபாய்');
note('note50',300,142,'#AEE0D8','#76BDB3','#1B6259','50','ஐம்பது ரூபாய்');

/* ---------- BIRYANI ---------- */
(function(){const r=rng(7);let g='';
 const cols=['#FFF3D6','#F7C65B','#F09A2A','#FBE3A1','#E2781E','#FFFBEA','#F4B544'];
 for(let i=0;i<330;i++){const a=r()*6.283,d=Math.sqrt(r())*86*(0.9+0.12*Math.sin(a*3));const x=150+Math.cos(a)*d,y=152+Math.sin(a)*d*0.95;
  g+=`<ellipse cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" rx="${(6+r()*3).toFixed(1)}" ry="2.1" fill="${cols[(r()*cols.length)|0]}" stroke="#B5651D" stroke-width=".5" transform="rotate(${(r()*180)|0} ${x.toFixed(1)} ${y.toFixed(1)})"/>`}
 let fo='';for(let i=0;i<26;i++){const a=r()*6.283,d=r()*70;const x=150+Math.cos(a)*d,y=152+Math.sin(a)*d;fo+=`<path d="M${x} ${y} q${4+r()*6} ${-5+r()*10} ${10+r()*6} ${-3+r()*6}" stroke="#6B3410" stroke-width="2.4" fill="none" stroke-linecap="round"/>`}
 let veins='';for(let i=-6;i<=6;i++){veins+=`<path d="M150 150 L${150+i*22} 20" stroke="#6FBF5A" stroke-width="1.4" opacity=".5"/><path d="M150 150 L${150+i*22} 280" stroke="#6FBF5A" stroke-width="1.4" opacity=".5"/>`}
 A('biryani',300,300,`<defs>
 <radialGradient id="pl" cx=".4" cy=".35" r=".8"><stop offset="0" stop-color="#F4F6F8"/><stop offset=".6" stop-color="#BFC6CC"/><stop offset="1" stop-color="#7E878F"/></radialGradient>
 <radialGradient id="pl2" cx=".6" cy=".65" r=".8"><stop offset="0" stop-color="#E9EDF0"/><stop offset="1" stop-color="#99A2AA"/></radialGradient>
 <radialGradient id="rice" cx=".4" cy=".35" r=".75"><stop offset="0" stop-color="#F8D98A"/><stop offset="1" stop-color="#D9801F"/></radialGradient>
 <linearGradient id="ck" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#C87430"/><stop offset=".6" stop-color="#8A3F1C"/><stop offset="1" stop-color="#5E2710"/></linearGradient>
 <clipPath id="lc"><circle cx="150" cy="150" r="118"/></clipPath></defs>
 <circle cx="150" cy="150" r="146" fill="url(#pl)"/><circle cx="150" cy="150" r="146" fill="none" stroke="#6C747B" stroke-width="2"/>
 <circle cx="150" cy="150" r="126" fill="url(#pl2)" stroke="#8A939B" stroke-width="2"/>
 <g clip-path="url(#lc)"><rect x="0" y="0" width="300" height="300" fill="#3C8D40"/><rect x="0" y="150" width="300" height="150" fill="#2F7A36"/>${veins}<path d="M20 150 H280" stroke="#A8DB7E" stroke-width="5"/></g>
 <circle cx="150" cy="150" r="118" fill="none" stroke="#1F5A28" stroke-width="2"/>
 <ellipse cx="156" cy="162" rx="98" ry="92" fill="#000" opacity=".22"/>
 <path d="M62 150 C58 96 104 60 152 62 C206 62 244 102 240 152 C238 206 198 244 148 242 C100 242 62 204 62 150Z" fill="url(#rice)" stroke="#B5651D" stroke-width="1.5"/>
 ${g}${fo}
 <g transform="rotate(-28 178 132)"><path d="M120 118 C128 92 176 86 204 104 C226 118 226 148 204 160 C176 174 128 168 120 142 Z" fill="url(#ck)" stroke="#4A1E0B" stroke-width="2"/><rect x="204" y="122" width="44" height="14" rx="7" fill="#F3E7CF" stroke="#B9A47C" stroke-width="1.5"/><circle cx="250" cy="123" r="8" fill="#F3E7CF" stroke="#B9A47C" stroke-width="1.5"/><circle cx="250" cy="136" r="8" fill="#F3E7CF" stroke="#B9A47C" stroke-width="1.5"/><path d="M134 120 C150 104 180 102 196 112" stroke="#E9A25C" stroke-width="5" fill="none" stroke-linecap="round" opacity=".8"/></g>
 <g transform="rotate(18 104 190)"><ellipse cx="104" cy="190" rx="30" ry="23" fill="#FFFDF6" stroke="#CFC6AE" stroke-width="2"/><circle cx="104" cy="190" r="12.5" fill="#F4B400" stroke="#D98E00" stroke-width="1.5"/><circle cx="100" cy="186" r="4" fill="#FFD95A"/></g>
 <g fill="none" stroke="#8E3B7A" stroke-width="4.5"><circle cx="196" cy="198" r="19"/><circle cx="182" cy="212" r="13"/><circle cx="112" cy="112" r="15"/></g>
 <g fill="none" stroke="#E7B9DA" stroke-width="1.6"><circle cx="196" cy="198" r="14"/><circle cx="182" cy="212" r="8.5"/><circle cx="112" cy="112" r="10"/></g>
 <g transform="rotate(35 222 150)"><path d="M204 150 A20 20 0 0 1 244 150 Z" fill="#F7E04A" stroke="#C9A80E" stroke-width="2"/><path d="M224 150 V131 M224 150 L210 138 M224 150 L238 138" stroke="#FFF7B0" stroke-width="1.6"/></g>
 <g fill="#2E9B45" stroke="#17642A" stroke-width="1.5"><path d="M140 86 q14 -16 28 0 q-14 12 -28 0Z"/><path d="M128 96 q4 -20 22 -14 q-4 18 -22 14Z"/><path d="M150 222 q16 -10 26 4 q-16 10 -26 -4Z"/></g>`)})();

/* ---------- THIEF HAND ---------- */
(function(){let st='';for(let i=0;i<11;i++){st+=`<rect x="${330+i*40}" y="80" width="20" height="150" fill="#1C1C1C"/>`}
 A('hand',740,310,`<defs><linearGradient id="gl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3A3A3D"/><stop offset=".5" stop-color="#1B1B1D"/><stop offset="1" stop-color="#0B0B0C"/></linearGradient>
 <linearGradient id="slv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".0"/><stop offset="1" stop-color="#000" stop-opacity=".35"/></linearGradient></defs>
 <rect x="326" y="80" width="414" height="150" fill="#F2EBDD"/>${st}<rect x="326" y="80" width="414" height="150" fill="url(#slv)"/>
 <rect x="296" y="70" width="44" height="170" rx="10" fill="#E9E1D0" stroke="#9A917D" stroke-width="2"/>
 <rect x="150" y="72" width="160" height="162" rx="46" fill="url(#gl)"/>
 <g transform="rotate(7 110 118)"><rect x="22" y="96" width="190" height="42" rx="21" fill="url(#gl)"/></g>
 <rect x="128" y="138" width="80" height="40" rx="20" fill="url(#gl)" stroke="#000" stroke-width="2"/>
 <rect x="138" y="176" width="72" height="38" rx="19" fill="url(#gl)" stroke="#000" stroke-width="2"/>
 <g transform="rotate(-24 120 205)"><rect x="34" y="184" width="150" height="44" rx="22" fill="url(#gl)" stroke="#000" stroke-width="2"/></g>
 <path d="M196 96 q40 -8 84 8 M190 150 q10 0 20 2 M196 196 q10 0 16 4" stroke="#5B5B60" stroke-width="4" fill="none" stroke-linecap="round"/>
 <path d="M44 108 q50 -2 96 12" stroke="#6A6A70" stroke-width="5" fill="none" stroke-linecap="round" opacity=".7"/>`)})();

/* ---------- THIEF BUST ---------- */
(function(){let st='';for(let i=0;i<8;i++){st+=`<rect x="0" y="${330+i*52}" width="460" height="26" fill="#1C1C1C"/>`}
 A('thief',460,560,`<defs><clipPath id="bd"><path d="M30 560 C30 420 110 350 230 350 C350 350 430 420 430 560Z"/></clipPath>
 <radialGradient id="sk" cx=".4" cy=".35" r=".8"><stop offset="0" stop-color="#E8B57A"/><stop offset="1" stop-color="#B9793F"/></radialGradient>
 <linearGradient id="bsh" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".35"/></linearGradient></defs>
 <g clip-path="url(#bd)"><rect x="0" y="330" width="460" height="240" fill="#F2EBDD"/>${st}<rect x="0" y="330" width="460" height="240" fill="url(#bsh)"/></g>
 <rect x="186" y="300" width="88" height="80" rx="20" fill="#B9793F"/>
 <ellipse cx="118" cy="212" rx="20" ry="30" fill="#C98A4E"/><ellipse cx="342" cy="212" rx="20" ry="30" fill="#B9793F"/>
 <ellipse cx="230" cy="208" rx="112" ry="128" fill="url(#sk)"/>
 <path d="M114 176 C104 70 170 28 230 28 C292 28 356 70 346 176 C300 150 160 150 114 176Z" fill="#1E1E20"/>
 <path d="M108 180 C150 148 310 148 352 180 L350 146 C300 118 160 118 110 146Z" fill="#35353A"/>
 <circle cx="230" cy="26" r="20" fill="#35353A"/>
 <path d="M112 190 C150 172 310 172 348 190 L346 250 C300 262 262 250 230 238 C198 250 160 262 114 250Z" fill="#141416"/>
 <ellipse cx="178" cy="218" rx="30" ry="19" fill="#FFFDF6"/><ellipse cx="282" cy="218" rx="30" ry="19" fill="#FFFDF6"/>
 <circle cx="190" cy="220" r="10" fill="#141416"/><circle cx="294" cy="220" r="10" fill="#141416"/>
 <path d="M146 196 L212 206 M314 196 L248 206" stroke="#141416" stroke-width="9" stroke-linecap="round"/>
 <path d="M222 252 q10 16 22 2" stroke="#8C5424" stroke-width="5" fill="none" stroke-linecap="round"/>
 <path d="M170 280 C200 312 270 312 296 274 C266 290 204 292 170 280Z" fill="#FFFDF6" stroke="#5C2E10" stroke-width="4" stroke-linejoin="round"/>
 <path d="M196 288 v12 M216 291 v13 M238 292 v13 M260 289 v12 M280 282 v10" stroke="#5C2E10" stroke-width="2.5"/>`)})();

/* ---------- SACK ---------- */
A('sack',280,320,`<defs><radialGradient id="sg" cx=".35" cy=".35" r=".9"><stop offset="0" stop-color="#D9B27C"/><stop offset="1" stop-color="#8C6A3C"/></radialGradient></defs>
 <path d="M96 60 C70 30 90 10 120 22 C136 8 150 8 164 22 C194 10 212 32 186 60 Z" fill="#B98F56" stroke="#6E5028" stroke-width="3"/>
 <path d="M92 70 C20 130 10 250 60 296 C110 322 180 322 226 296 C276 250 262 130 190 70 Z" fill="url(#sg)" stroke="#6E5028" stroke-width="3"/>
 <rect x="84" y="56" width="114" height="20" rx="10" fill="#5B3F1C"/>
 <text x="140" y="238" text-anchor="middle" font-size="130" font-weight="800" fill="#3E2A10">₹</text>`);

/* ---------- PHONE ---------- */
(function(){let rows='';for(let i=0;i<4;i++){rows+=`<rect x="44" y="${440+i*62}" width="292" height="48" rx="10" fill="#fff" stroke="#DDE3EC"/><circle cx="72" cy="${464+i*62}" r="13" fill="${['#F2C94C','#6FCF97','#56CCF2','#BB6BD9'][i]}"/><rect x="96" y="${454+i*62}" width="${110+i*14}" height="8" rx="4" fill="#B8C2D0"/><rect x="96" y="${468+i*62}" width="70" height="6" rx="3" fill="#D5DCE6"/><rect x="276" y="${458+i*62}" width="44" height="10" rx="5" fill="#B8C2D0"/>`}
 A('phone',380,740,`<defs><linearGradient id="hd" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2D6AA3"/><stop offset="1" stop-color="#153A5E"/></linearGradient>
 <linearGradient id="bdy" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3A3A3E"/><stop offset="1" stop-color="#0E0E10"/></linearGradient></defs>
 <rect x="0" y="0" width="380" height="740" rx="50" fill="url(#bdy)"/>
 <rect x="16" y="16" width="348" height="708" rx="36" fill="#F1F4F9"/>
 <path d="M16 52 a36 36 0 0 1 36 -36 h276 a36 36 0 0 1 36 36 v178 h-348z" fill="url(#hd)"/>
 <rect x="150" y="28" width="80" height="20" rx="10" fill="#0E0E10"/>
 <text x="44" y="100" font-size="26" font-weight="800" fill="#fff" font-family="Bebas Neue" letter-spacing="3">MY BANK</text>
 <text x="44" y="134" font-size="20" font-weight="400" fill="#BFD6EC">சேமிப்பு கணக்கு</text>
 <circle cx="316" cy="96" r="22" fill="#fff" opacity=".2"/>
 <rect x="32" y="170" width="316" height="220" rx="20" fill="#fff" stroke="#DDE3EC" stroke-width="2"/>
 <text x="56" y="222" font-size="22" font-weight="600" fill="#6B7788">Available Balance</text>
 <text x="56" y="306" font-size="64" font-weight="800" fill="#12283D">₹1,000<tspan font-size="34" fill="#6B7788">.00</tspan></text>
 <rect x="56" y="336" width="120" height="30" rx="15" fill="#E3F6EA"/><text x="116" y="358" text-anchor="middle" font-size="18" font-weight="800" fill="#1E8A4A">✓ SAFE</text>
 ${rows}`)})();

/* ---------- BANK ---------- */
(function(){let cols='';for(let i=0;i<5;i++){const x=96+i*108;cols+=`<rect x="${x-6}" y="226" width="62" height="16" fill="#D8CDB4"/><rect x="${x}" y="242" width="50" height="210" fill="url(#cg)"/><path d="M${x+12} 246 V448 M${x+25} 246 V448 M${x+38} 246 V448" stroke="#A99C7F" stroke-width="2" opacity=".6"/><rect x="${x-8}" y="452" width="66" height="16" fill="#D8CDB4"/>`}
 A('bank',680,560,`<defs><linearGradient id="cg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#F4ECD9"/><stop offset=".5" stop-color="#E4D9C0"/><stop offset="1" stop-color="#BDB094"/></linearGradient>
 <linearGradient id="rf" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3C7AA0"/><stop offset="1" stop-color="#1D4563"/></linearGradient></defs>
 <path d="M340 14 L654 150 H26 Z" fill="url(#rf)" stroke="#143247" stroke-width="3"/>
 <path d="M340 52 L560 136 H120 Z" fill="#E9DFC8" stroke="#143247" stroke-width="2"/>
 <circle cx="340" cy="106" r="24" fill="#F2C230" stroke="#8A6A0A" stroke-width="3"/><text x="340" y="118" text-anchor="middle" font-size="34" font-weight="800" fill="#5A4300">₹</text>
 <rect x="40" y="150" width="600" height="76" fill="#F1E8D3" stroke="#9E9175" stroke-width="2"/>
 <text x="340" y="210" text-anchor="middle" font-size="60" font-weight="900" fill="#1D4563" font-family="Noto Serif Tamil" letter-spacing="6">வங்கி</text>
 <rect x="70" y="226" width="540" height="242" fill="#8F8468"/>
 <rect x="290" y="300" width="100" height="168" fill="#2A2118"/><rect x="298" y="308" width="40" height="160" fill="#4A3A28"/><rect x="342" y="308" width="40" height="160" fill="#4A3A28"/>
 ${cols}
 <rect x="40" y="468" width="600" height="26" fill="#E4D9C0" stroke="#9E9175" stroke-width="2"/><rect x="20" y="494" width="640" height="28" fill="#D2C6AB" stroke="#9E9175" stroke-width="2"/><rect x="0" y="522" width="680" height="38" fill="#BFB295" stroke="#9E9175" stroke-width="2"/>`)})();

/* ---------- CALENDAR base ---------- */
A('calendar',300,330,`<rect x="0" y="20" width="300" height="310" rx="14" fill="#FBF8F0" stroke="#B9B2A0" stroke-width="2"/>
 <path d="M0 34 a14 14 0 0 1 14 -14 h272 a14 14 0 0 1 14 14 v66 h-300z" fill="#D8402B"/>
 <g fill="#2B2B2B"><rect x="66" y="0" width="16" height="50" rx="8"/><rect x="218" y="0" width="16" height="50" rx="8"/></g>
 <g stroke="#E4DDCB" stroke-width="2"><path d="M24 250 H276 M24 290 H276"/></g>`);

/* ---------- SHOP ---------- */
(function(){let aw='';for(let i=0;i<10;i++){const x=40+i*80;aw+=`<path d="M${x} 150 h80 v88 a40 40 0 0 1 -80 0z" fill="${i%2?'#F7EFE0':'#D8402B'}" stroke="#7A2114" stroke-width="2"/>`}
 let br='';const r=rng(3);for(let i=0;i<26;i++){br+=`<rect x="${70+r()*700}" y="${270+r()*330}" width="46" height="16" fill="#D9C7A0" opacity=".7"/>`}
 let pl='';for(let i=0;i<6;i++){pl+=`<ellipse cx="420" cy="${498-i*9}" rx="62" ry="10" fill="#DDE2E6" stroke="#7E878F" stroke-width="2"/>`}
 A('shop',880,700,`<defs><linearGradient id="cu" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#E7A868"/><stop offset=".45" stop-color="#B86A2B"/><stop offset="1" stop-color="#6E3A12"/></linearGradient>
 <linearGradient id="wd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#A06A3A"/><stop offset="1" stop-color="#6B4320"/></linearGradient></defs>
 <rect x="50" y="20" width="780" height="130" rx="10" fill="#1F5B3A" stroke="#0F3220" stroke-width="4"/>
 <rect x="64" y="34" width="752" height="102" rx="6" fill="none" stroke="#F2C230" stroke-width="3"/>
 <text x="440" y="112" text-anchor="middle" font-size="76" font-weight="800" fill="#F7D046" font-family="Baloo Thambi 2">பிரியாணி கடை</text>
 <rect x="60" y="150" width="760" height="550" fill="#F1E3C6" stroke="#8C7B58" stroke-width="3"/>${br}
 <rect x="60" y="520" width="760" height="180" fill="url(#wd)" stroke="#3E2610" stroke-width="3"/>
 <path d="M60 560 H820 M60 610 H820 M60 660 H820" stroke="#3E2610" stroke-width="2" opacity=".5"/>
 <rect x="40" y="500" width="800" height="30" rx="6" fill="#C08A54" stroke="#3E2610" stroke-width="3"/>
 <ellipse cx="216" cy="366" rx="96" ry="18" fill="#8A4A1A" stroke="#4A240A" stroke-width="3"/>
 <path d="M112 372 C96 450 120 500 216 500 C312 500 336 450 320 372 Z" fill="url(#cu)" stroke="#4A240A" stroke-width="3"/>
 <path d="M124 366 C140 326 292 326 308 366 Z" fill="url(#cu)" stroke="#4A240A" stroke-width="3"/><circle cx="216" cy="332" r="12" fill="#4A240A"/>
 <path d="M130 420 C170 440 262 440 302 420" stroke="#F3C592" stroke-width="5" fill="none" opacity=".6"/>
 ${pl}
 <rect x="548" y="296" width="250" height="196" rx="6" fill="#7A4E25" stroke="#3E2610" stroke-width="3"/><rect x="562" y="310" width="222" height="168" fill="#23262B"/>
 <text x="673" y="346" text-anchor="middle" font-size="27" font-weight="800" fill="#F7EFE0" font-family="Kavivanar">இன்றைய விலை</text>
 <path d="M584 356 H762" stroke="#F7EFE0" stroke-width="2" opacity=".6"/>
 <text x="673" y="388" text-anchor="middle" font-size="24" fill="#F7D046" font-family="Kavivanar">சிக்கன் பிரியாணி</text>
 ${aw}<rect x="30" y="140" width="820" height="18" rx="6" fill="#7A2114"/>`)})();

/* ---------- PRICE TAG ---------- */
A('tag',260,130,`<defs><linearGradient id="tg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#E9C892"/><stop offset="1" stop-color="#C99E5E"/></linearGradient></defs>
 <path d="M52 4 H248 a8 8 0 0 1 8 8 V118 a8 8 0 0 1 -8 8 H52 L4 65 Z" fill="url(#tg)" stroke="#7A5A28" stroke-width="3"/><circle cx="44" cy="65" r="11" fill="#F7F3EA" stroke="#7A5A28" stroke-width="3"/>`);

/* ---------- COIN ---------- */
A('coin',120,120,`<defs><radialGradient id="cn" cx=".35" cy=".3" r=".9"><stop offset="0" stop-color="#FFE9A3"/><stop offset="1" stop-color="#B8860B"/></radialGradient><radialGradient id="cn2" cx=".35" cy=".3" r=".9"><stop offset="0" stop-color="#F4F6F8"/><stop offset="1" stop-color="#8E979F"/></radialGradient></defs>
 <circle cx="60" cy="60" r="58" fill="url(#cn)" stroke="#7A5A08" stroke-width="2.5"/><circle cx="60" cy="60" r="39" fill="url(#cn2)" stroke="#6C747B" stroke-width="2"/>
 <text x="60" y="78" text-anchor="middle" font-size="46" font-weight="800" fill="#3B4248">10</text>`);

/* ---------- MAGNIFIER ---------- */
A('magnifier',300,300,`<defs><radialGradient id="mg" cx=".35" cy=".3" r=".9"><stop offset="0" stop-color="#fff" stop-opacity=".75"/><stop offset="1" stop-color="#9FD3E8" stop-opacity=".35"/></radialGradient></defs>
 <g transform="rotate(45 190 190)"><rect x="176" y="150" width="34" height="150" rx="14" fill="#2B2B2B"/><rect x="180" y="150" width="10" height="150" rx="5" fill="#5A5A5A"/></g>
 <circle cx="116" cy="116" r="98" fill="url(#mg)"/><circle cx="116" cy="116" r="98" fill="none" stroke="#2B2B2B" stroke-width="18"/><circle cx="116" cy="116" r="98" fill="none" stroke="#6A6A6A" stroke-width="4"/>
 <path d="M60 96 q14 -40 56 -46" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round" opacity=".9"/>`);

/* ---------- STICKMEN on paper (channel mascot = "நீங்க") ---------- */
function stick(name,body){A(name,300,400,`<path d="M8 14 L290 6 L296 392 L12 396 Z" fill="#FBF8F0" stroke="#CFC8B6" stroke-width="2"/><g fill="none" stroke="#161616" stroke-width="11" stroke-linecap="round" stroke-linejoin="round">${body}</g>`,{border:false})}
stick('man_happy',`<circle cx="150" cy="104" r="50" fill="#FBF8F0"/><path d="M150 154 q4 60 0 110"/><path d="M150 264 l-42 96 M150 264 l44 94"/><path d="M150 186 q-50 -30 -78 -84 M150 186 q50 -30 80 -86"/><path d="M128 96 q8 -12 16 0 M158 96 q8 -12 16 0" stroke-width="7"/><path d="M126 118 q24 26 50 0" stroke-width="7"/>`);
stick('man_shock',`<circle cx="150" cy="108" r="50" fill="#FBF8F0"/><path d="M150 158 q-6 56 0 108"/><path d="M150 266 l-34 96 M150 266 l40 94"/><path d="M150 190 q-48 10 -84 -6 M150 190 q50 10 86 -4"/><circle cx="132" cy="98" r="7" fill="#161616" stroke-width="5"/><circle cx="170" cy="98" r="7" fill="#161616" stroke-width="5"/><ellipse cx="151" cy="130" rx="10" ry="14" stroke-width="7"/><path d="M214 60 l14 -22 M228 82 l24 -10 M84 60 l-14 -22" stroke-width="6"/>`);
stick('man_think',`<circle cx="150" cy="108" r="50" fill="#FBF8F0"/><path d="M150 158 q6 56 0 108"/><path d="M150 266 l-38 96 M150 266 l38 94"/><path d="M150 190 q-36 26 -46 60 M150 190 q34 18 20 -44"/><path d="M126 100 h16 M160 96 h16" stroke-width="7"/><path d="M134 132 q16 -8 30 2" stroke-width="7"/><path d="M226 70 q0 -24 22 -24 q22 0 22 20 q0 16 -20 24 v12 M250 122 v2" stroke-width="8" stroke="#D8402B"/>`);

/* ---------- extra generic library ---------- */
note('note500',380,176,'#C9D2C4','#9EAE9A','#3E5140','500','ஐநூறு ரூபாய்');
note('note200',340,160,'#F6D9A8','#EDB45F','#8A4B0C','200','இருநூறு ரூபாய்');
A('phone_blank',380,740,`<defs><linearGradient id="bdy2" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3A3A3E"/><stop offset="1" stop-color="#0E0E10"/></linearGradient></defs>
 <rect x="0" y="0" width="380" height="740" rx="50" fill="url(#bdy2)"/><rect x="16" y="16" width="348" height="708" rx="36" fill="#F1F4F9"/><rect x="150" y="28" width="80" height="20" rx="10" fill="#0E0E10"/>`);
stick('man_sad',`<circle cx="150" cy="112" r="50" fill="#FBF8F0"/><path d="M150 162 q-10 56 -2 106"/><path d="M148 268 l-30 94 M148 268 l36 94"/><path d="M150 194 q-30 40 -34 84 M150 194 q30 40 36 82"/><path d="M126 104 h14 M162 104 h14" stroke-width="7"/><path d="M130 138 q22 -18 44 0" stroke-width="7"/><path d="M196 96 q10 16 0 26" stroke="#2D6AA3" stroke-width="6"/>`);
stick('man_point',`<circle cx="140" cy="104" r="50" fill="#FBF8F0"/><path d="M140 154 q4 60 0 110"/><path d="M140 264 l-40 96 M140 264 l42 94"/><path d="M140 186 q60 -10 128 -52 M140 186 q-40 30 -52 70"/><path d="M122 96 h14 M152 96 h14" stroke-width="7"/><path d="M120 120 q22 18 44 0" stroke-width="7"/>`);
stick('man_walk',`<circle cx="156" cy="104" r="50" fill="#FBF8F0"/><path d="M156 154 q-4 56 -8 108"/><path d="M148 262 q-10 50 -56 84 M148 262 q30 40 60 96"/><path d="M154 186 q-40 26 -66 56 M154 186 q36 30 62 34"/><path d="M146 96 h4 M176 96 h4" stroke-width="8"/><path d="M150 124 q16 10 30 -2" stroke-width="7"/>`);
A('clock',300,300,`<defs><radialGradient id="ck1" cx=".4" cy=".35" r=".8"><stop offset="0" stop-color="#FFFDF6"/><stop offset="1" stop-color="#D9D2BE"/></radialGradient></defs>
 <circle cx="150" cy="150" r="144" fill="#D8402B"/><circle cx="150" cy="150" r="144" fill="none" stroke="#7A2114" stroke-width="4"/><circle cx="150" cy="150" r="118" fill="url(#ck1)" stroke="#7A2114" stroke-width="3"/>
 ${Array.from({length:12},(_,i)=>`<rect x="146" y="42" width="8" height="${i%3?14:26}" fill="#161616" transform="rotate(${i*30} 150 150)"/>`).join('')}
 <path d="M150 150 L150 76" stroke="#161616" stroke-width="10" stroke-linecap="round"/><path d="M150 150 L204 176" stroke="#161616" stroke-width="8" stroke-linecap="round"/><circle cx="150" cy="150" r="10" fill="#D8402B" stroke="#161616" stroke-width="3"/>`);
A('bulb',260,340,`<defs><radialGradient id="bl" cx=".4" cy=".35" r=".8"><stop offset="0" stop-color="#FFF6B8"/><stop offset=".6" stop-color="#FFD21F"/><stop offset="1" stop-color="#D99A00"/></radialGradient></defs>
 <path d="M130 14 C54 14 20 72 20 124 C20 176 62 204 76 244 H184 C198 204 240 176 240 124 C240 72 206 14 130 14Z" fill="url(#bl)" stroke="#8A6A0A" stroke-width="4"/>
 <path d="M100 236 L112 150 L130 176 L148 150 L160 236" fill="none" stroke="#8A6A0A" stroke-width="6" stroke-linejoin="round"/>
 <rect x="78" y="244" width="104" height="26" rx="6" fill="#9AA3AD" stroke="#4B535A" stroke-width="3"/><rect x="84" y="270" width="92" height="24" rx="6" fill="#7E878F" stroke="#4B535A" stroke-width="3"/><path d="M100 294 h60 l-12 28 h-36z" fill="#3B4248"/>
 <path d="M62 84 q20 -44 62 -50" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round" opacity=".8"/>`);
A('house',460,420,`<defs><linearGradient id="hw" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#F4ECD9"/><stop offset="1" stop-color="#CFC3A8"/></linearGradient><linearGradient id="hr" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#E0573F"/><stop offset="1" stop-color="#9E2A19"/></linearGradient></defs>
 <rect x="300" y="40" width="50" height="110" fill="#8F8468" stroke="#5E563F" stroke-width="3"/>
 <rect x="60" y="190" width="340" height="226" fill="url(#hw)" stroke="#9E9175" stroke-width="3"/>
 <path d="M230 20 L450 206 H10 Z" fill="url(#hr)" stroke="#6E1C10" stroke-width="4" stroke-linejoin="round"/>
 <rect x="196" y="282" width="78" height="134" fill="#5E3B1C" stroke="#2E1B0A" stroke-width="3"/><circle cx="258" cy="352" r="6" fill="#F2C230"/>
 <rect x="94" y="246" width="70" height="70" fill="#9FD3E8" stroke="#5E563F" stroke-width="4"/><path d="M129 246 v70 M94 281 h70" stroke="#5E563F" stroke-width="3"/>
 <rect x="304" y="246" width="70" height="70" fill="#9FD3E8" stroke="#5E563F" stroke-width="4"/><path d="M339 246 v70 M304 281 h70" stroke="#5E563F" stroke-width="3"/>`);
A('piggy',420,330,`<defs><radialGradient id="pg" cx=".38" cy=".3" r=".9"><stop offset="0" stop-color="#FFC2CF"/><stop offset=".6" stop-color="#F08CA6"/><stop offset="1" stop-color="#B85473"/></radialGradient></defs>
 <path d="M96 250 v60 h44 v-44 M270 266 v44 h44 v-60" fill="#C96483" stroke="#7E2F49" stroke-width="3"/>
 <ellipse cx="206" cy="176" rx="160" ry="118" fill="url(#pg)" stroke="#7E2F49" stroke-width="4"/>
 <path d="M300 78 l44 -44 l8 70z" fill="#F08CA6" stroke="#7E2F49" stroke-width="4" stroke-linejoin="round"/>
 <ellipse cx="366" cy="186" rx="40" ry="34" fill="#F7A6BA" stroke="#7E2F49" stroke-width="4"/><ellipse cx="356" cy="186" rx="6" ry="10" fill="#7E2F49"/><ellipse cx="380" cy="186" rx="6" ry="10" fill="#7E2F49"/>
 <circle cx="306" cy="140" r="9" fill="#161616"/><rect x="170" y="62" width="76" height="14" rx="7" fill="#7E2F49"/>
 <path d="M46 170 q-34 -10 -26 -40 q8 -22 26 -6" fill="none" stroke="#7E2F49" stroke-width="7" stroke-linecap="round"/>`);
A('laptop',520,340,`<defs><linearGradient id="ls" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2D6AA3"/><stop offset="1" stop-color="#153A5E"/></linearGradient><linearGradient id="lb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#DDE2E6"/><stop offset="1" stop-color="#9AA3AD"/></linearGradient></defs>
 <rect x="70" y="10" width="380" height="250" rx="16" fill="#2B2F36" stroke="#111418" stroke-width="3"/><rect x="88" y="28" width="344" height="210" fill="url(#ls)"/>
 <path d="M112 196 l60 -60 l50 34 l70 -86 l80 60" fill="none" stroke="#FFD21F" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>
 <path d="M10 268 h500 l-30 56 h-440z" fill="url(#lb)" stroke="#5B636B" stroke-width="3"/><rect x="216" y="276" width="88" height="12" rx="6" fill="#7E878F"/>`);
A('cart',420,360,`<defs><linearGradient id="ct" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#DDE2E6"/><stop offset="1" stop-color="#8E979F"/></linearGradient></defs>
 <path d="M14 30 h60 l54 210 h220" fill="none" stroke="#2B2F36" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>
 <path d="M96 84 h300 l-40 130 h-226z" fill="url(#ct)" stroke="#2B2F36" stroke-width="6" stroke-linejoin="round"/>
 <path d="M150 84 l14 130 M210 84 l6 130 M270 84 l-4 130 M330 84 l-14 130 M106 128 h278 M118 172 h252" stroke="#5B636B" stroke-width="4"/>
 <circle cx="158" cy="306" r="30" fill="#2B2F36"/><circle cx="158" cy="306" r="12" fill="#9AA3AD"/><circle cx="320" cy="306" r="30" fill="#2B2F36"/><circle cx="320" cy="306" r="12" fill="#9AA3AD"/>`);
A('globe',320,320,`<defs><radialGradient id="gb" cx=".36" cy=".3" r=".9"><stop offset="0" stop-color="#8FD0EE"/><stop offset=".6" stop-color="#2D8AC0"/><stop offset="1" stop-color="#13496E"/></radialGradient><clipPath id="gc"><circle cx="160" cy="160" r="148"/></clipPath></defs>
 <circle cx="160" cy="160" r="150" fill="url(#gb)" stroke="#0C3350" stroke-width="4"/>
 <g clip-path="url(#gc)" fill="#4DA862" stroke="#1F5A28" stroke-width="3"><path d="M40 70 q50 -30 90 0 q20 30 -10 60 q10 40 -30 50 q-50 -10 -60 -60z"/><path d="M180 150 q40 -20 70 10 q30 40 0 90 q-40 30 -60 -20 q-30 -40 -10 -80z"/><path d="M200 40 q40 0 60 30 q-20 20 -50 10z"/></g>
 <path d="M70 86 q30 -40 76 -44" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round" opacity=".7"/>`);
A('rocket',240,440,`<defs><linearGradient id="rk" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFFDF6"/><stop offset="1" stop-color="#B9B2A0"/></linearGradient><linearGradient id="fl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFD21F"/><stop offset="1" stop-color="#D8402B"/></linearGradient></defs>
 <path d="M90 330 q30 100 30 100 q0 0 30 -100z" fill="url(#fl)" stroke="#8A2A10" stroke-width="3"/>
 <path d="M56 250 L10 340 L72 312 Z M184 250 L230 340 L168 312 Z" fill="#D8402B" stroke="#6E1C10" stroke-width="3" stroke-linejoin="round"/>
 <path d="M120 8 C60 70 56 200 66 330 H174 C184 200 180 70 120 8Z" fill="url(#rk)" stroke="#5E563F" stroke-width="4"/>
 <path d="M120 8 C96 34 82 62 76 96 H164 C158 62 144 34 120 8Z" fill="#D8402B" stroke="#6E1C10" stroke-width="3"/>
 <circle cx="120" cy="170" r="32" fill="#9FD3E8" stroke="#2B2F36" stroke-width="7"/><rect x="66" y="300" width="108" height="30" fill="#2B2F36"/>`);
A('coins',260,240,`<defs><linearGradient id="cs" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFE9A3"/><stop offset=".5" stop-color="#E7B531"/><stop offset="1" stop-color="#9C6F06"/></linearGradient></defs>
 ${Array.from({length:6},(_,i)=>`<path d="M30 ${196-i*30} v22 a100 26 0 0 0 200 0 v-22z" fill="url(#cs)" stroke="#7A5A08" stroke-width="3"/><ellipse cx="130" cy="${196-i*30}" rx="100" ry="26" fill="#FFE9A3" stroke="#7A5A08" stroke-width="3"/>`).join('')}
 <text x="130" y="60" text-anchor="middle" font-size="34" font-weight="800" fill="#7A5A08">₹</text>`);

/* ---------- helpers for the extended library ---------- */
const LG=(id,a,b,v)=>`<linearGradient id="${id}" x1="0" y1="0" x2="${v?0:1}" y2="1"><stop offset="0" stop-color="${a}"/><stop offset="1" stop-color="${b}"/></linearGradient>`;
const RG=(id,a,b)=>`<radialGradient id="${id}" cx=".35" cy=".3" r=".9"><stop offset="0" stop-color="${a}"/><stop offset="1" stop-color="${b}"/></radialGradient>`;
/*@ext_science.js@*/
/* ---------- SCIENCE ---------- */
A('atom',340,340,`<defs>${RG('atom_n','#FF9A7A','#C2361C')}</defs>
 <g fill="none" stroke="#2D6AA3" stroke-width="9"><ellipse cx="170" cy="170" rx="150" ry="52"/><ellipse cx="170" cy="170" rx="150" ry="52" transform="rotate(60 170 170)"/><ellipse cx="170" cy="170" rx="150" ry="52" transform="rotate(-60 170 170)"/></g>
 <circle cx="170" cy="170" r="34" fill="url(#atom_n)" stroke="#7A1E0C" stroke-width="4"/>
 <circle cx="320" cy="170" r="14" fill="#FFD21F" stroke="#8A6A00" stroke-width="3"/><circle cx="95" cy="40" r="14" fill="#FFD21F" stroke="#8A6A00" stroke-width="3"/><circle cx="95" cy="300" r="14" fill="#FFD21F" stroke="#8A6A00" stroke-width="3"/>`);
A('dna',220,460,`<g stroke-linecap="round">${Array.from({length:13},(_,i)=>{const y=24+i*34,a=Math.sin(i*.62)*78;return `<path d="M${110-a} ${y} L${110+a} ${y}" stroke="${i%2?'#E7B531':'#4DA862'}" stroke-width="10"/><circle cx="${110-a}" cy="${y}" r="9" fill="#D8402B"/><circle cx="${110+a}" cy="${y}" r="9" fill="#2D6AA3"/>`}).join('')}</g>
 <path d="${Array.from({length:40},(_,i)=>{const y=24+i*408/39;return (i?'L':'M')+(110-Math.sin((y-24)/34*.62)*78).toFixed(1)+' '+y.toFixed(1)}).join(' ')}" fill="none" stroke="#B02A18" stroke-width="12" stroke-linecap="round"/>
 <path d="${Array.from({length:40},(_,i)=>{const y=24+i*408/39;return (i?'L':'M')+(110+Math.sin((y-24)/34*.62)*78).toFixed(1)+' '+y.toFixed(1)}).join(' ')}" fill="none" stroke="#1E4F80" stroke-width="12" stroke-linecap="round"/>`);
A('microscope',320,420,`<defs>${LG('micro_g','#5E6A75','#1F262D')}${LG('micro_b','#E9EDF0','#9AA3AD')}</defs>
 <rect x="40" y="370" width="250" height="36" rx="10" fill="url(#micro_g)" stroke="#11161B" stroke-width="4"/>
 <path d="M200 370 v-110 q0 -60 -60 -90" fill="none" stroke="#2B333B" stroke-width="30" stroke-linecap="round"/>
 <rect x="70" y="250" width="150" height="20" rx="5" fill="url(#micro_b)" stroke="#2B333B" stroke-width="4"/>
 <g transform="rotate(-28 120 120)"><rect x="92" y="20" width="56" height="190" rx="10" fill="url(#micro_b)" stroke="#2B333B" stroke-width="5"/><rect x="84" y="10" width="72" height="34" rx="8" fill="#2B333B"/><rect x="104" y="208" width="32" height="40" fill="#2B333B"/></g>
 <circle cx="214" cy="300" r="20" fill="#9AA3AD" stroke="#2B333B" stroke-width="5"/>`);
A('flask',280,380,`<defs>${LG('flask_l','#7CE0B8','#1E9A6A',1)}</defs>
 <path d="M106 20 h68 v120 l92 190 q10 34 -26 40 H40 q-36 -6 -26 -40 l92 -190z" fill="#EAF6F8" fill-opacity=".9" stroke="#2B4A55" stroke-width="7" stroke-linejoin="round"/>
 <path d="M64 240 h152 l46 92 q8 24 -20 28 H38 q-28 -4 -20 -28z" fill="url(#flask_l)"/>
 <circle cx="110" cy="290" r="12" fill="#C9F5E2"/><circle cx="160" cy="260" r="8" fill="#C9F5E2"/><circle cx="140" cy="318" r="6" fill="#C9F5E2"/>
 <rect x="96" y="8" width="88" height="22" rx="6" fill="#2B4A55"/><path d="M120 60 v80" stroke="#fff" stroke-width="8" opacity=".55" stroke-linecap="round"/>`);
A('testtube',150,420,`<defs>${LG('tt_l','#FF8A6B','#C2361C',1)}</defs>
 <path d="M40 20 h70 v320 a35 35 0 0 1 -70 0z" fill="#EAF6F8" stroke="#2B4A55" stroke-width="6"/>
 <path d="M43 200 h64 v140 a32 32 0 0 1 -64 0z" fill="url(#tt_l)"/><rect x="30" y="10" width="90" height="22" rx="6" fill="#2B4A55"/>
 <path d="M58 60 v120" stroke="#fff" stroke-width="7" opacity=".6" stroke-linecap="round"/><circle cx="72" cy="300" r="8" fill="#FFD2C4"/>`);
A('beaker',300,340,`<defs>${LG('bk_l','#8EC5FF','#2D6AA3',1)}</defs>
 <path d="M40 24 h220 l-12 22 v250 q0 28 -28 28 H80 q-28 0 -28 -28 V46z" fill="#EAF6F8" stroke="#2B4A55" stroke-width="7" stroke-linejoin="round"/>
 <path d="M55 170 h190 v126 q0 22 -22 22 H77 q-22 0 -22 -22z" fill="url(#bk_l)"/>
 <path d="M70 100 h40 M70 150 h60 M70 200 h40 M70 250 h60" stroke="#2B4A55" stroke-width="5"/><path d="M230 60 v220" stroke="#fff" stroke-width="9" opacity=".6" stroke-linecap="round"/>`);
A('planet',440,300,`<defs>${RG('pl_b','#FFD9A0','#C9782A')}<clipPath id="pl_c"><rect x="0" y="0" width="440" height="150"/></clipPath></defs>
 <ellipse cx="220" cy="160" rx="210" ry="56" fill="none" stroke="#8A5A20" stroke-width="22"/>
 <circle cx="220" cy="150" r="120" fill="url(#pl_b)" stroke="#7A4A14" stroke-width="5"/>
 <path d="M110 120 q110 -26 220 0 M104 170 q116 24 232 0" stroke="#B26A20" stroke-width="12" fill="none" opacity=".55"/>
 <path d="M10 160 a210 56 0 0 0 420 0" fill="none" stroke="#C99A55" stroke-width="22"/><path d="M10 160 a210 56 0 0 0 420 0" fill="none" stroke="#7A4A14" stroke-width="4"/>`);
A('sun',360,360,`<defs>${RG('sun_g','#FFF3A0','#F29A10')}</defs>
 <g stroke="#E2700A" stroke-width="18" stroke-linecap="round">${Array.from({length:12},(_,i)=>`<path d="M180 22 v40" transform="rotate(${i*30} 180 180)"/>`).join('')}</g>
 <circle cx="180" cy="180" r="104" fill="url(#sun_g)" stroke="#C25A06" stroke-width="6"/>`);
A('moon',300,300,`<defs>${RG('moon_g','#FFFBE6','#C9C2A2')}</defs>
 <path d="M200 30 a130 130 0 1 0 70 210 a110 110 0 1 1 -70 -210z" fill="url(#moon_g)" stroke="#7E7652" stroke-width="5"/>
 <circle cx="110" cy="190" r="16" fill="#B5AD8A"/><circle cx="150" cy="240" r="10" fill="#B5AD8A"/><circle cx="96" cy="120" r="9" fill="#B5AD8A"/>`);
A('cell',380,300,`<defs>${RG('cell_g','#E4F7D8','#93CF7A')}${RG('cell_n','#C79BE8','#7A3FB0')}</defs>
 <path d="M60 150 q-40 -120 120 -130 q170 -10 180 110 q14 130 -150 150 q-130 10 -150 -130z" fill="url(#cell_g)" stroke="#3F7A2A" stroke-width="7"/>
 <ellipse cx="200" cy="150" rx="62" ry="50" fill="url(#cell_n)" stroke="#4A1E70" stroke-width="5"/><circle cx="212" cy="140" r="14" fill="#4A1E70"/>
 <ellipse cx="110" cy="120" rx="26" ry="12" fill="#F29A10" stroke="#8A4B0C" stroke-width="3" transform="rotate(-20 110 120)"/><ellipse cx="300" cy="190" rx="26" ry="12" fill="#F29A10" stroke="#8A4B0C" stroke-width="3" transform="rotate(30 300 190)"/>
 <circle cx="130" cy="210" r="9" fill="#3F7A2A"/><circle cx="290" cy="100" r="9" fill="#3F7A2A"/><circle cx="250" cy="230" r="7" fill="#3F7A2A"/>`);
A('virus',340,340,`<defs>${RG('vir_g','#FF8FA3','#B0203E')}</defs>
 <g stroke="#7A1028" stroke-width="10" stroke-linecap="round">${Array.from({length:12},(_,i)=>`<g transform="rotate(${i*30} 170 170)"><path d="M170 72 v-40"/><circle cx="170" cy="28" r="14" fill="#FFD21F" stroke-width="4"/></g>`).join('')}</g>
 <circle cx="170" cy="170" r="100" fill="url(#vir_g)" stroke="#7A1028" stroke-width="6"/>
 <circle cx="140" cy="140" r="16" fill="#7A1028" opacity=".45"/><circle cx="200" cy="190" r="22" fill="#7A1028" opacity=".45"/><circle cx="150" cy="215" r="10" fill="#7A1028" opacity=".45"/>`);
A('magnet',320,320,`<path d="M40 40 h80 v130 a50 50 0 0 0 100 0 v-130 h80 v130 a130 130 0 0 1 -260 0z" fill="#D8402B" stroke="#6E1C10" stroke-width="6" stroke-linejoin="round"/>
 <rect x="40" y="40" width="80" height="60" fill="#E9EDF0" stroke="#4A525A" stroke-width="6"/><rect x="200" y="40" width="80" height="60" fill="#E9EDF0" stroke="#4A525A" stroke-width="6"/>
 <path d="M70 230 q60 70 140 0" stroke="#fff" stroke-width="9" fill="none" opacity=".4" stroke-linecap="round"/>`);
A('battery',380,200,`<defs>${LG('bat_g','#7CE08A','#2A9A3E',1)}</defs>
 <rect x="20" y="30" width="310" height="140" rx="22" fill="#E9EDF0" stroke="#2B333B" stroke-width="8"/><rect x="330" y="70" width="34" height="60" rx="8" fill="#2B333B"/>
 <rect x="38" y="48" width="200" height="104" rx="12" fill="url(#bat_g)"/><path d="M150 62 l-30 50 h34 l-22 46 l56 -64 h-36 l24 -32z" fill="#FFD21F" stroke="#8A6A00" stroke-width="4" stroke-linejoin="round"/>`);
A('telescope',420,380,`<defs>${LG('tel_g','#5F8FC7','#1E4F80')}</defs>
 <path d="M200 220 l-90 150 M200 220 l10 150 M200 220 l100 150" stroke="#5E4A2E" stroke-width="12" stroke-linecap="round"/>
 <g transform="rotate(-24 210 170)"><rect x="40" y="140" width="330" height="70" rx="12" fill="url(#tel_g)" stroke="#11304F" stroke-width="5"/><rect x="350" y="124" width="56" height="102" rx="10" fill="#E7B531" stroke="#7A5A08" stroke-width="5"/><rect x="10" y="156" width="40" height="38" rx="6" fill="#2B333B"/><rect x="180" y="134" width="20" height="82" fill="#E7B531"/></g>`);
A('satellite',420,300,`<defs>${LG('sat_p','#5F8FC7','#1E3F70')}</defs>
 <g stroke="#11304F" stroke-width="4">${[0,1].map(k=>`<rect x="${k?272:18}" y="100" width="130" height="100" fill="url(#sat_p)"/><path d="M${k?272:18} 150 h130 M${k?315:61} 100 v100 M${k?359:105} 100 v100" stroke="#9EC3EC" stroke-width="3"/>`).join('')}</g>
 <path d="M148 150 h124" stroke="#4A525A" stroke-width="10"/><rect x="170" y="90" width="80" height="120" rx="14" fill="#E7B531" stroke="#7A5A08" stroke-width="5"/>
 <path d="M210 90 v-40" stroke="#4A525A" stroke-width="6"/><path d="M180 50 q30 -40 60 0z" fill="#E9EDF0" stroke="#4A525A" stroke-width="5"/>`);
A('lightning',220,380,`<path d="M140 10 L30 210 h76 l-40 160 L200 150 h-82 l62 -140z" fill="#FFD21F" stroke="#9A6A00" stroke-width="8" stroke-linejoin="round"/><path d="M128 40 l-60 116" stroke="#FFF6C4" stroke-width="10" stroke-linecap="round"/>`);
A('gear',320,320,`<defs>${RG('gear_g','#E9EDF0','#7E8790')}</defs>
 <path d="${Array.from({length:10},(_,i)=>{const a0=i*36*Math.PI/180,a1=a0+.24,a2=a0+.38,a3=a0+.62;const P=(r,a)=>(160+r*Math.cos(a)).toFixed(1)+' '+(160+r*Math.sin(a)).toFixed(1);return (i?'L':'M')+P(118,a0)+' L'+P(150,a1)+' L'+P(150,a2)+' L'+P(118,a3)}).join(' ')}Z" fill="url(#gear_g)" stroke="#3A4148" stroke-width="6" stroke-linejoin="round"/>
 <circle cx="160" cy="160" r="46" fill="#3A4148"/><circle cx="160" cy="160" r="24" fill="#C9CED3"/>`);
A('chart_up',440,340,`<rect x="10" y="10" width="420" height="320" rx="14" fill="#FBF8F0" stroke="#CFC8B6" stroke-width="3"/>
 <path d="M50 290 h360 M50 290 v-250" stroke="#2B333B" stroke-width="6" stroke-linecap="round"/>
 ${[0,1,2,3].map(i=>`<rect x="${78+i*82}" y="${236-i*50}" width="54" height="${54+i*50}" fill="${['#9EC3EC','#7DB0E6','#4F8FD6','#2D6AA3'][i]}" stroke="#1E3F70" stroke-width="3"/>`).join('')}
 <path d="M80 220 L170 170 L250 186 L390 70" fill="none" stroke="#2A9A3E" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/><path d="M350 60 l46 4 l-8 44" fill="none" stroke="#2A9A3E" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>`);
A('chart_down',440,340,`<rect x="10" y="10" width="420" height="320" rx="14" fill="#FBF8F0" stroke="#CFC8B6" stroke-width="3"/>
 <path d="M50 290 h360 M50 290 v-250" stroke="#2B333B" stroke-width="6" stroke-linecap="round"/>
 ${[0,1,2,3].map(i=>`<rect x="${78+i*82}" y="${86+i*50}" width="54" height="${204-i*50}" fill="${['#FFB3A3','#F48A74','#E35E46','#C2361C'][i]}" stroke="#7A1E0C" stroke-width="3"/>`).join('')}
 <path d="M80 80 L170 140 L250 120 L390 250" fill="none" stroke="#C2361C" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/><path d="M350 256 l44 0 l-2 -44" fill="none" stroke="#C2361C" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>`);
A('drop',220,300,`<defs>${RG('drop_g','#BFE6FF','#2D8AC0')}</defs><path d="M110 14 q90 130 90 180 a90 90 0 0 1 -180 0 q0 -50 90 -180z" fill="url(#drop_g)" stroke="#13496E" stroke-width="6"/><path d="M70 190 q0 40 34 60" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round" opacity=".7"/>`);
A('fire',260,340,`<defs>${LG('fire_o','#FFD21F','#E2400A',1)}${LG('fire_i','#FFF6C4','#FFB21F',1)}</defs>
 <path d="M130 10 q30 80 80 120 q50 60 20 140 q-30 70 -100 70 q-80 0 -106 -80 q-20 -70 40 -130 q0 50 30 60 q-20 -100 36 -180z" fill="url(#fire_o)" stroke="#8A2A10" stroke-width="6" stroke-linejoin="round"/>
 <path d="M130 170 q40 50 40 100 q0 50 -44 50 q-46 0 -46 -50 q0 -40 30 -60 q0 30 14 34 q-10 -40 6 -74z" fill="url(#fire_i)"/>`);
A('seedling',260,300,`<defs>${LG('seed_s','#9A6A3E','#5E3A1C',1)}</defs>
 <path d="M30 230 q100 -40 200 0 v60 H30z" fill="url(#seed_s)" stroke="#3E2410" stroke-width="5"/>
 <path d="M130 232 q-4 -70 0 -120" stroke="#2A7A3A" stroke-width="10" fill="none" stroke-linecap="round"/>
 <path d="M130 140 q-70 0 -90 -70 q70 -10 90 70z" fill="#4DA862" stroke="#1F5A28" stroke-width="5"/><path d="M130 116 q60 -10 80 -76 q-74 0 -80 76z" fill="#6CC46F" stroke="#1F5A28" stroke-width="5"/>`);
A('tree',360,440,`<defs>${RG('tree_g','#8AD47A','#2F7A2E')}</defs>
 <path d="M160 440 q10 -80 6 -170 h28 q-4 90 6 170z" fill="#7A4A24" stroke="#3E2410" stroke-width="5"/>
 <path d="M180 20 q90 0 110 80 q60 20 50 90 q-10 80 -100 76 q-30 40 -90 20 q-80 20 -110 -46 q-40 -60 10 -110 q10 -100 130 -110z" fill="url(#tree_g)" stroke="#1F5A28" stroke-width="6"/>
 <circle cx="130" cy="140" r="12" fill="#D8402B"/><circle cx="240" cy="190" r="12" fill="#D8402B"/><circle cx="200" cy="100" r="12" fill="#D8402B"/>`);
A('cloud',420,280,`<defs>${LG('cl_g','#FFFFFF','#C9D6E0',1)}</defs><path transform="translate(0,40)" d="M90 200 a70 70 0 0 1 -10 -138 a90 90 0 0 1 170 -20 a80 80 0 0 1 120 70 a64 64 0 0 1 -30 88z" fill="url(#cl_g)" stroke="#6E8496" stroke-width="6" stroke-linejoin="round"/>`);
A('rain',420,380,`<defs>${LG('rn_g','#AEBBC6','#6E7E8C',1)}</defs><g transform="translate(0,40)"><path d="M90 200 a70 70 0 0 1 -10 -138 a90 90 0 0 1 170 -20 a80 80 0 0 1 120 70 a64 64 0 0 1 -30 88z" fill="url(#rn_g)" stroke="#3E4C58" stroke-width="6" stroke-linejoin="round"/>
 <g stroke="#2D8AC0" stroke-width="10" stroke-linecap="round">${[90,150,210,270,330].map((x,i)=>`<path d="M${x} ${232+(i%2)*20} l-14 40"/>`).join('')}</g></g>`);

/*@end ext_science.js@*/
/*@ext_med.js@*/
/* ---------- MEDICINE / BODY ---------- */
A('pill',300,160,`<defs>${LG('pill_a','#FF8A74','#C2361C',1)}${LG('pill_b','#FFFFFF','#C9CED3',1)}</defs>
 <g transform="rotate(-18 150 80)"><path d="M150 30 h-70 a50 50 0 0 0 0 100 h70z" fill="url(#pill_a)" stroke="#6E1C10" stroke-width="6"/><path d="M150 30 h70 a50 50 0 0 1 0 100 h-70z" fill="url(#pill_b)" stroke="#4A525A" stroke-width="6"/><path d="M70 52 h60" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity=".6"/></g>`);
A('tablets',320,250,`<defs>${RG('tab_g','#FFFFFF','#C9CED3')}</defs>${[[80,120],[170,80],[250,140],[150,170]].map(([x,y],i)=>`<circle cx="${x}" cy="${y}" r="56" fill="url(#tab_g)" stroke="#5E6A75" stroke-width="6"/><path d="M${x-36} ${y} h72" stroke="#8E979F" stroke-width="6" transform="rotate(${i*40} ${x} ${y})"/>`).join('')}`);
A('medicine',240,360,`<defs>${LG('med_b','#F0A04A','#A8560E')}</defs>
 <rect x="50" y="20" width="140" height="56" rx="10" fill="#FBF8F0" stroke="#4A525A" stroke-width="6"/><path d="M50 44 h140" stroke="#C9CED3" stroke-width="4"/>
 <rect x="30" y="76" width="180" height="270" rx="26" fill="url(#med_b)" stroke="#5E2E06" stroke-width="6"/>
 <rect x="48" y="150" width="144" height="130" rx="10" fill="#FBF8F0" stroke="#5E2E06" stroke-width="4"/><path d="M120 176 v78 M81 215 h78" stroke="#D8402B" stroke-width="20" stroke-linecap="round"/>`);
A('syringe',440,200,`<defs>${LG('syr_l','#9EE6FF','#2D8AC0',1)}</defs>
 <g transform="rotate(-20 220 100)"><rect x="90" y="66" width="230" height="68" rx="10" fill="#EAF6F8" stroke="#2B4A55" stroke-width="6"/><rect x="200" y="74" width="114" height="52" fill="url(#syr_l)"/>
 <path d="M120 66 v24 M150 66 v20 M180 66 v24 M210 66 v20 M240 66 v24 M270 66 v20" stroke="#2B4A55" stroke-width="4"/>
 <rect x="320" y="86" width="40" height="28" fill="#9AA3AD" stroke="#2B4A55" stroke-width="4"/><path d="M360 100 h70" stroke="#5E6A75" stroke-width="6" stroke-linecap="round"/>
 <rect x="40" y="86" width="52" height="28" fill="#9AA3AD" stroke="#2B4A55" stroke-width="4"/><rect x="18" y="54" width="26" height="92" rx="8" fill="#5E6A75" stroke="#2B333B" stroke-width="4"/></g>`);
A('heart',340,310,`<defs>${RG('heart_g','#FF8FA3','#B0203E')}</defs><path d="M170 290 C40 200 10 150 10 96 a80 80 0 0 1 160 -30 a80 80 0 0 1 160 30 c0 54 -30 104 -160 194z" fill="url(#heart_g)" stroke="#6E0F22" stroke-width="7" stroke-linejoin="round"/>
 <path d="M60 90 q10 -40 50 -44" stroke="#fff" stroke-width="14" fill="none" stroke-linecap="round" opacity=".55"/><path d="M60 160 h60 l20 -40 l26 80 l22 -60 l14 20 h60" fill="none" stroke="#FFF6F0" stroke-width="10" stroke-linejoin="round" stroke-linecap="round"/>`);
A('stethoscope',340,380,`<path d="M80 30 v110 a90 90 0 0 0 180 0 v-110" fill="none" stroke="#2B333B" stroke-width="16" stroke-linecap="round"/>
 <circle cx="80" cy="26" r="14" fill="#9AA3AD" stroke="#2B333B" stroke-width="5"/><circle cx="260" cy="26" r="14" fill="#9AA3AD" stroke="#2B333B" stroke-width="5"/>
 <path d="M170 230 v50 q0 50 60 50 q40 0 40 -40" fill="none" stroke="#2B333B" stroke-width="16" stroke-linecap="round"/>
 <circle cx="270" cy="270" r="40" fill="#C9CED3" stroke="#2B333B" stroke-width="8"/><circle cx="270" cy="270" r="18" fill="#7E8790"/>`);
A('hospital',600,500,`<defs>${LG('hos_w','#FFFFFF','#C9CED3')}</defs>
 <rect x="40" y="120" width="520" height="360" fill="url(#hos_w)" stroke="#4A525A" stroke-width="6"/>
 <rect x="200" y="40" width="200" height="100" fill="url(#hos_w)" stroke="#4A525A" stroke-width="6"/><path d="M300 56 v68 M266 90 h68" stroke="#D8402B" stroke-width="22"/>
 ${[0,1,2,3].map(c=>[0,1].map(r=>`<rect x="${78+c*124+(c>1?24:0)}" y="${170+r*110}" width="72" height="70" fill="#9FD3E8" stroke="#2B4A55" stroke-width="4"/>`).join('')).join('')}
 <rect x="252" y="370" width="96" height="110" fill="#2D6AA3" stroke="#11304F" stroke-width="5"/><path d="M300 370 v110" stroke="#11304F" stroke-width="4"/><rect x="20" y="470" width="560" height="22" fill="#9AA3AD"/>`);
A('ambulance',560,320,`<defs>${LG('amb_w','#FFFFFF','#C9CED3')}</defs>
 <path d="M20 70 h330 v190 H20z" fill="url(#amb_w)" stroke="#4A525A" stroke-width="6"/><path d="M350 120 h110 l70 80 v60 H350z" fill="url(#amb_w)" stroke="#4A525A" stroke-width="6" stroke-linejoin="round"/>
 <path d="M370 136 h80 l50 60 h-130z" fill="#9FD3E8" stroke="#2B4A55" stroke-width="4"/><rect x="20" y="190" width="510" height="22" fill="#D8402B"/>
 <path d="M185 92 v80 M145 132 h80" stroke="#D8402B" stroke-width="24"/><rect x="150" y="40" width="70" height="30" rx="6" fill="#2D8AC0" stroke="#11304F" stroke-width="4"/>
 <circle cx="120" cy="270" r="40" fill="#2B2F36"/><circle cx="120" cy="270" r="16" fill="#9AA3AD"/><circle cx="440" cy="270" r="40" fill="#2B2F36"/><circle cx="440" cy="270" r="16" fill="#9AA3AD"/>`);
A('thermometer',140,420,`<rect x="44" y="20" width="52" height="300" rx="26" fill="#FBF8F0" stroke="#4A525A" stroke-width="6"/><circle cx="70" cy="350" r="50" fill="#D8402B" stroke="#6E1C10" stroke-width="6"/>
 <rect x="60" y="120" width="20" height="230" fill="#D8402B"/>${[60,100,140,180,220,260].map(y=>`<path d="M96 ${y} h22" stroke="#4A525A" stroke-width="4"/>`).join('')}`);
A('bandage',420,260,`<g transform="translate(20,40) rotate(-25 190 90)"><rect x="20" y="50" width="340" height="80" rx="40" fill="#F2C9A0" stroke="#9A6A3E" stroke-width="6"/><rect x="140" y="58" width="100" height="64" rx="8" fill="#FBEEDC" stroke="#C99A6E" stroke-width="4"/>
 ${[0,1,2,3].map(i=>`<circle cx="${60+i*20}" cy="${78+(i%2)*24}" r="4" fill="#C99A6E"/><circle cx="${270+i*20}" cy="${78+(i%2)*24}" r="4" fill="#C99A6E"/>`).join('')}</g>`);
A('bacteria',360,260,`<defs>${LG('bac_g','#A8E86A','#4F9A22')}</defs>
 <rect x="40" y="70" width="230" height="110" rx="55" fill="url(#bac_g)" stroke="#2F5A12" stroke-width="6" transform="rotate(-12 155 125)"/>
 <g stroke="#2F5A12" stroke-width="5" fill="none" stroke-linecap="round"><path d="M270 110 q40 -10 50 -50 M50 150 q-30 20 -36 60 M150 60 q-10 -30 10 -50 M180 190 q10 30 -10 56"/></g>
 <circle cx="120" cy="120" r="14" fill="#2F5A12" opacity=".5"/><circle cx="190" cy="110" r="18" fill="#2F5A12" opacity=".5"/><circle cx="230" cy="95" r="10" fill="#2F5A12" opacity=".5"/>`);
A('brain',360,300,`<defs>${RG('brain_g','#FFC2CF','#D9708A')}</defs>
 <path d="M180 270 q-30 10 -60 -10 q-50 10 -70 -36 q-46 -20 -30 -70 q-20 -50 30 -80 q10 -50 70 -50 q40 -30 80 0 q50 -20 90 20 q60 10 56 70 q30 40 0 80 q0 50 -60 56 q-30 30 -70 10 q-20 20 -36 10z" fill="url(#brain_g)" stroke="#8A2E44" stroke-width="7" stroke-linejoin="round"/>
 <g fill="none" stroke="#8A2E44" stroke-width="6" stroke-linecap="round"><path d="M180 40 q-14 60 6 110 q16 50 -6 110"/><path d="M80 90 q30 10 40 40 M70 170 q40 -10 60 20 M260 80 q-30 20 -30 50 M290 170 q-40 0 -60 30 M120 230 q10 -30 40 -30 M250 236 q-10 -30 -40 -30"/></g>`);
A('tooth',260,320,`<defs>${LG('tooth_g','#FFFFFF','#D6CFC0')}</defs><path d="M60 30 q70 -30 140 0 q50 20 30 110 q-16 70 -30 140 q-10 30 -30 0 q-16 -60 -40 -60 q-24 0 -40 60 q-20 30 -30 0 q-14 -70 -30 -140 q-20 -90 30 -110z" fill="url(#tooth_g)" stroke="#7E7652" stroke-width="7" stroke-linejoin="round"/><path d="M80 70 q20 -20 50 -14" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round"/>`);
A('lungs',380,340,`<defs>${RG('lung_g','#FFB3BF','#C4506A')}</defs>
 <path d="M190 20 v120 M190 120 q-30 10 -50 40 M190 120 q30 10 50 40" stroke="#8A2E44" stroke-width="14" fill="none" stroke-linecap="round"/>
 <path d="M150 90 q-40 -10 -80 40 q-50 70 -40 160 q10 40 60 30 q70 -10 80 -60 q10 -80 -20 -170z" fill="url(#lung_g)" stroke="#8A2E44" stroke-width="7"/>
 <path d="M230 90 q40 -10 80 40 q50 70 40 160 q-10 40 -60 30 q-70 -10 -80 -60 q-10 -80 20 -170z" fill="url(#lung_g)" stroke="#8A2E44" stroke-width="7"/>`);
A('firstaid',380,320,`<defs>${LG('fa_g','#FF6B57','#B0241A')}</defs>
 <path d="M140 60 v-30 h100 v30" fill="none" stroke="#6E1C10" stroke-width="12"/><rect x="20" y="60" width="340" height="240" rx="26" fill="url(#fa_g)" stroke="#6E1C10" stroke-width="7"/>
 <rect x="150" y="110" width="80" height="140" rx="8" fill="#FBF8F0"/><rect x="120" y="140" width="140" height="80" rx="8" fill="#FBF8F0"/>`);
A('xray',300,380,`<rect x="10" y="10" width="280" height="360" rx="16" fill="#16222E" stroke="#4A525A" stroke-width="6"/>
 <g fill="none" stroke="#DCEAF4" stroke-width="7" stroke-linecap="round" opacity=".9"><path d="M150 50 v280"/>${[0,1,2,3,4,5].map(i=>`<path d="M150 ${90+i*36} q-60 -6 -96 30 M150 ${90+i*36} q60 -6 96 30"/>`).join('')}<circle cx="150" cy="40" r="22"/></g>`);
function stickX(name,body,under,over){A(name,300,400,`<path d="M8 14 L290 6 L296 392 L12 396 Z" fill="#FBF8F0" stroke="#CFC8B6" stroke-width="2"/>${under||''}<g fill="none" stroke="#161616" stroke-width="11" stroke-linecap="round" stroke-linejoin="round">${body}</g>${over||''}`,{border:false})}
stickX('man_doctor',`<circle cx="150" cy="104" r="50" fill="#FBF8F0"/><path d="M150 264 l-40 96 M150 264 l42 94"/><path d="M150 190 q-46 20 -60 66 M150 190 q46 10 70 -30"/><path d="M128 96 h12 M160 96 h12" stroke-width="7"/><path d="M128 120 q22 16 44 0" stroke-width="7"/>`,
 `<path d="M150 154 v110" stroke="#161616" stroke-width="11" stroke-linecap="round"/>`,
 `<path d="M112 162 h76 l26 140 h-128z" fill="#FFFFFF" stroke="#5E6A75" stroke-width="6" stroke-linejoin="round"/><path d="M150 162 v140 M150 162 l-22 40 M150 162 l22 40" stroke="#5E6A75" stroke-width="5" fill="none"/><path d="M128 170 q-6 60 22 70 q28 -10 22 -70" fill="none" stroke="#2D6AA3" stroke-width="7"/><circle cx="150" cy="244" r="11" fill="#2D6AA3"/><rect x="170" y="214" width="30" height="30" rx="4" fill="#D8402B"/><path d="M185 218 v22 M174 229 h22" stroke="#fff" stroke-width="5"/>`);
stickX('man_sick',`<circle cx="150" cy="116" r="50" fill="#F7D6CC"/><path d="M150 166 q-10 56 -2 106"/><path d="M148 272 l-30 92 M148 272 l36 92"/><path d="M150 198 q-36 26 -44 70 M150 198 q36 26 44 70"/><path d="M126 114 q8 6 16 0 M160 114 q8 6 16 0" stroke-width="6"/><path d="M132 146 q18 -12 36 0" stroke-width="7"/>`,
 '',`<path d="M104 70 q46 -22 92 0 l-6 30 q-40 -16 -80 0z" fill="#FFFFFF" stroke="#5E6A75" stroke-width="5" stroke-linejoin="round"/><path d="M118 80 h64 M122 90 h56" stroke="#9FD3E8" stroke-width="4"/><ellipse cx="122" cy="132" rx="11" ry="7" fill="#E35E46" opacity=".55"/><ellipse cx="180" cy="132" rx="11" ry="7" fill="#E35E46" opacity=".55"/><path d="M212 96 q8 14 0 22 q-8 -8 0 -22z M224 132 q7 12 0 19 q-7 -7 0 -19z M80 110 q7 12 0 19 q-7 -7 0 -19z" fill="#2D8AC0"/><path d="M72 196 q-10 10 0 20 q10 10 0 20 M228 196 q10 10 0 20 q-10 10 0 20" fill="none" stroke="#5E6A75" stroke-width="4" stroke-linecap="round"/>`);

/*@end ext_med.js@*/
/*@ext_hist.js@*/
/* ---------- HISTORY / CULTURE ---------- */
A('crown',360,260,`<defs>${LG('crown_g','#FFE9A3','#C28A0B',1)}</defs>
 <path d="M30 220 L20 60 L100 130 L180 30 L260 130 L340 60 L330 220z" fill="url(#crown_g)" stroke="#7A5A08" stroke-width="7" stroke-linejoin="round"/>
 <rect x="26" y="200" width="308" height="44" rx="8" fill="#E7B531" stroke="#7A5A08" stroke-width="6"/>
 <circle cx="180" cy="160" r="20" fill="#D8402B" stroke="#6E1C10" stroke-width="4"/><circle cx="100" cy="176" r="14" fill="#2D6AA3" stroke="#11304F" stroke-width="4"/><circle cx="260" cy="176" r="14" fill="#4DA862" stroke="#1F5A28" stroke-width="4"/>
 <circle cx="20" cy="56" r="12" fill="#FFE9A3" stroke="#7A5A08" stroke-width="4"/><circle cx="180" cy="26" r="12" fill="#FFE9A3" stroke="#7A5A08" stroke-width="4"/><circle cx="340" cy="56" r="12" fill="#FFE9A3" stroke="#7A5A08" stroke-width="4"/>`);
A('castle',560,460,`<defs>${LG('cas_g','#D6CFC0','#8E8670')}</defs>
 <g fill="url(#cas_g)" stroke="#4E4836" stroke-width="6" stroke-linejoin="round">
 <path d="M20 160 h30 v-30 h30 v30 h30 v-30 h30 v30 h10 v290 H20z"/><path d="M400 160 h10 v-30 h30 v30 h30 v-30 h30 v30 h30 v290 H400z"/>
 <path d="M150 220 h40 v-30 h40 v30 h40 v-30 h40 v30 h40 v230 H150z"/></g>
 <path d="M240 450 v-90 a40 40 0 0 1 80 0 v90z" fill="#5E3A1C" stroke="#3E2410" stroke-width="5"/>
 <rect x="70" y="220" width="30" height="50" rx="14" fill="#2B2F36"/><rect x="450" y="220" width="30" height="50" rx="14" fill="#2B2F36"/>
 <path d="M85 130 v-90" stroke="#4E4836" stroke-width="6"/><path d="M85 40 l70 20 l-70 20z" fill="#D8402B" stroke="#6E1C10" stroke-width="4"/>`);
A('temple',460,580,`<defs>${LG('tem_g','#F6D49A','#B8813A')}${LG('tem_s','#D9A45C','#8A5A22')}${RG('tem_d','#FFE9A3','#C28A0B')}</defs>
 <path d="M20 572 h420 v-26 h-420z" fill="url(#tem_s)" stroke="#5E3A10" stroke-width="4"/><path d="M50 546 h360 v-22 h-360z" fill="url(#tem_g)" stroke="#5E3A10" stroke-width="4"/>
 <rect x="74" y="404" width="312" height="120" fill="url(#tem_g)" stroke="#5E3A10" stroke-width="5"/>
 ${[0,1,2,3,4,5].map(i=>`<rect x="${92+i*50}" y="420" width="16" height="104" fill="url(#tem_s)" stroke="#5E3A10" stroke-width="3"/><rect x="${86+i*50}" y="412" width="28" height="12" fill="#F6D49A" stroke="#5E3A10" stroke-width="3"/>`).join('')}
 <path d="M200 524 v-66 a30 30 0 0 1 60 0 v66z" fill="#2E1A0A" stroke="#5E3A10" stroke-width="4"/>
 ${Array.from({length:8},(_,i)=>{const y=404-(i+1)*38,w=292-i*30,x=230-w/2;return `<path d="M${x-8} ${y+38} L${x+6} ${y} H${x+w-6} L${x+w+8} ${y+38}Z" fill="url(#tem_g)" stroke="#5E3A10" stroke-width="4" stroke-linejoin="round"/><path d="M${x} ${y+8} H${x+w}" stroke="#8A5A22" stroke-width="3"/>`+Array.from({length:Math.max(2,7-i)},(_,k)=>{const n=Math.max(2,7-i),cx=x+w*(k+.5)/n;return `<path d="M${cx-8} ${y+34} v-12 a8 8 0 0 1 16 0 v12z" fill="#5E3A10" opacity=".75"/>`}).join('')}).join('')}
 <path d="M186 100 q44 -74 88 0 q0 18 -44 18 q-44 0 -44 -18z" fill="url(#tem_g)" stroke="#5E3A10" stroke-width="4"/><path d="M206 96 q24 -40 48 0" fill="none" stroke="#8A5A22" stroke-width="3"/>
 <path d="M222 44 h16 l-3 -20 h-10z" fill="url(#tem_d)" stroke="#7A5A08" stroke-width="3"/><circle cx="230" cy="16" r="9" fill="url(#tem_d)" stroke="#7A5A08" stroke-width="3"/>
 <path d="M96 404 L210 100" stroke="#fff" stroke-width="6" opacity=".25"/>`);
A('pyramid',520,340,`<defs>${LG('pyr_a','#F7D894','#C99A40')}${LG('pyr_b','#C99A40','#8A6420')}</defs>
 <path d="M260 20 L20 320 H300z" fill="url(#pyr_a)" stroke="#6E4A10" stroke-width="6" stroke-linejoin="round"/><path d="M260 20 L300 320 H500z" fill="url(#pyr_b)" stroke="#6E4A10" stroke-width="6" stroke-linejoin="round"/>
 <g stroke="#8A6420" stroke-width="3" opacity=".7">${[100,160,220,280].map(y=>`<path d="M${260-(y-20)*0.8} ${y} L${260+(y-20)*0.13} ${y}"/>`).join('')}</g>`);
A('scroll',420,300,`<defs>${LG('scr_g','#FBEFD2','#D9BE88',1)}</defs>
 <rect x="60" y="50" width="300" height="200" fill="url(#scr_g)" stroke="#7A5A28" stroke-width="5"/>
 <rect x="30" y="30" width="40" height="240" rx="20" fill="#C99A55" stroke="#6E4A10" stroke-width="5"/><rect x="350" y="30" width="40" height="240" rx="20" fill="#C99A55" stroke="#6E4A10" stroke-width="5"/>
 <g stroke="#8A6A3E" stroke-width="6" stroke-linecap="round">${[90,125,160,195].map((y,i)=>`<path d="M100 ${y} h${[220,190,210,140][i]}"/>`).join('')}</g>`);
A('sword',140,460,`<defs>${LG('swd_g','#FFFFFF','#9AA3AD')}</defs>
 <path d="M70 10 L96 50 V320 H44 V50z" fill="url(#swd_g)" stroke="#4A525A" stroke-width="5" stroke-linejoin="round"/><path d="M70 30 v280" stroke="#C9CED3" stroke-width="4"/>
 <rect x="10" y="320" width="120" height="24" rx="10" fill="#C28A0B" stroke="#6E4A08" stroke-width="5"/><rect x="58" y="344" width="24" height="80" fill="#5E3A1C" stroke="#3E2410" stroke-width="4"/><circle cx="70" cy="436" r="18" fill="#C28A0B" stroke="#6E4A08" stroke-width="5"/>`);
A('shield',320,380,`<defs>${LG('shd_g','#5F8FC7','#1E3F70')}</defs>
 <path d="M160 14 L300 60 Q300 260 160 366 Q20 260 20 60z" fill="url(#shd_g)" stroke="#E7B531" stroke-width="14" stroke-linejoin="round"/>
 <path d="M160 14 L300 60 Q300 260 160 366 Q20 260 20 60z" fill="none" stroke="#6E4A08" stroke-width="4"/><path d="M160 90 l20 44 h48 l-38 28 l14 46 l-44 -28 l-44 28 l14 -46 l-38 -28 h48z" fill="#FFD21F" stroke="#8A6A00" stroke-width="4" stroke-linejoin="round"/>`);
A('ship',560,480,`<defs>${LG('ship_h','#A9743E','#5E3A1C',1)}${LG('ship_s','#FFF6E0','#E0CDA0')}</defs>
 <path d="M250 60 V330 M392 110 V330" stroke="#3E2410" stroke-width="12" stroke-linecap="round"/>
 <path d="M150 96 q100 -22 200 0 q-22 86 0 190 q-100 24 -200 0 q24 -100 0 -190z" fill="url(#ship_s)" stroke="#7A5A28" stroke-width="6" stroke-linejoin="round"/>
 ${[0,1,2].map(i=>`<path d="M${170+i*60} 92 q14 96 -4 198" stroke="#D8402B" stroke-width="16" opacity=".8" fill="none"/>`).join('')}
 <path d="M330 150 q62 -14 124 0 q-14 60 0 126 q-62 14 -124 0 q14 -64 0 -126z" fill="url(#ship_s)" stroke="#7A5A28" stroke-width="6" stroke-linejoin="round"/><path d="M392 144 q10 68 0 136" stroke="#D8402B" stroke-width="14" opacity=".8" fill="none"/>
 <path d="M250 58 l-84 14 l84 22z" fill="#D8402B" stroke="#6E1C10" stroke-width="4" stroke-linejoin="round"/><circle cx="212" cy="74" r="7" fill="#FFD21F"/>
 <path d="M20 318 q20 -60 62 -84 q-4 60 28 86 h330 q50 -10 70 -64 q30 60 -20 150 q-10 22 -40 22 H130 q-70 -10 -110 -110z" fill="url(#ship_h)" stroke="#3E2410" stroke-width="7" stroke-linejoin="round"/>
 <path d="M60 352 H470 M84 388 H456" stroke="#3E2410" stroke-width="4" opacity=".6"/>${[0,1,2,3,4,5].map(i=>`<circle cx="${150+i*56}" cy="370" r="9" fill="#2E1A0A"/>`).join('')}
 <path d="M10 446 q40 -22 80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t60 0" fill="none" stroke="#CFE6F5" stroke-width="12" stroke-linecap="round"/><path d="M10 446 q40 -22 80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t60 0" fill="none" stroke="#2D8AC0" stroke-width="5" stroke-linecap="round"/>`);
A('oldmap',460,340,`<defs>${LG('map_g','#F6E3B4','#CFAE6A')}</defs>
 <path d="M20 40 l140 -20 l140 30 l140 -20 v280 l-140 20 l-140 -30 l-140 20z" fill="url(#map_g)" stroke="#7A5A28" stroke-width="6" stroke-linejoin="round"/><path d="M160 20 v290 M300 50 v290" stroke="#B08A48" stroke-width="4"/>
 <path d="M60 260 q60 -80 140 -40 t130 -60 t80 -90" fill="none" stroke="#D8402B" stroke-width="7" stroke-dasharray="16 12" stroke-linecap="round"/><path d="M390 50 l26 26 M416 50 l-26 26" stroke="#D8402B" stroke-width="9" stroke-linecap="round"/>
 <path d="M80 110 q30 -30 60 0 q-20 30 -60 0z" fill="#9AC07A" stroke="#4F6A2E" stroke-width="3"/>`);
A('hourglass',240,380,`<defs>${LG('hg_s','#FFD98A','#D8A030',1)}</defs>
 <rect x="20" y="14" width="200" height="30" rx="8" fill="#7A4A24" stroke="#3E2410" stroke-width="5"/><rect x="20" y="336" width="200" height="30" rx="8" fill="#7A4A24" stroke="#3E2410" stroke-width="5"/>
 <path d="M44 44 h152 q0 100 -60 146 q60 46 60 146 H44 q0 -100 60 -146 q-60 -46 -60 -146z" fill="#EAF6F8" fill-opacity=".85" stroke="#2B4A55" stroke-width="6"/>
 <path d="M70 90 h100 q-10 60 -50 88 q-40 -28 -50 -88z" fill="url(#hg_s)"/><path d="M60 330 q60 -70 120 0z" fill="url(#hg_s)"/><path d="M120 190 v130" stroke="#D8A030" stroke-width="5" stroke-dasharray="6 8"/>`);
A('book',380,300,`<defs>${LG('book_g','#E35E46','#9A2414')}</defs>
 <path d="M190 40 q-80 -30 -170 0 v240 q90 -30 170 0 q80 -30 170 0 v-240 q-90 -30 -170 0z" fill="#FBF8F0" stroke="#5E563F" stroke-width="6" stroke-linejoin="round"/><path d="M190 40 v240" stroke="#5E563F" stroke-width="5"/>
 <g stroke="#B5AD8A" stroke-width="5" stroke-linecap="round">${[90,125,160,195].map(y=>`<path d="M50 ${y} q60 -14 110 0 M220 ${y} q60 -14 110 0"/>`).join('')}</g><path d="M20 280 q90 -30 170 0 q80 -30 170 0 v14 q-90 -26 -170 2 q-80 -28 -170 -2z" fill="url(#book_g)" stroke="#5E1C10" stroke-width="4"/>`);
A('books',340,320,`${[['#2D6AA3','#11304F',0],['#4DA862','#1F5A28',1],['#E35E46','#6E1C10',2],['#E7B531','#7A5A08',3]].map(([c,k,i])=>`<rect x="${30+(i%2)*20}" y="${230-i*64}" width="${280-(i%2)*30}" height="60" rx="8" fill="${c}" stroke="${k}" stroke-width="5"/><rect x="${44+(i%2)*20}" y="${242-i*64}" width="${250-(i%2)*30}" height="10" fill="#FBF8F0" opacity=".6"/>`).join('')}`);
A('pillar',200,460,`<defs>${LG('pil_g','#FFFFFF','#B5AD9A')}</defs>
 <rect x="10" y="10" width="180" height="40" rx="6" fill="url(#pil_g)" stroke="#5E563F" stroke-width="5"/><rect x="34" y="50" width="132" height="350" fill="url(#pil_g)" stroke="#5E563F" stroke-width="5"/>
 <path d="M62 60 v330 M88 60 v330 M112 60 v330 M138 60 v330" stroke="#B5AD9A" stroke-width="5"/><rect x="10" y="400" width="180" height="48" rx="6" fill="url(#pil_g)" stroke="#5E563F" stroke-width="5"/>`);
A('flag',300,420,`<defs>${LG('flg_g','#FF6B57','#B0241A')}</defs><path d="M40 20 v390" stroke="#5E3A1C" stroke-width="14" stroke-linecap="round"/><path d="M46 36 q60 -20 120 6 t120 0 v150 q-60 26 -120 0 t-120 -6z" fill="url(#flg_g)" stroke="#6E1C10" stroke-width="6" stroke-linejoin="round"/><circle cx="40" cy="18" r="14" fill="#E7B531" stroke="#7A5A08" stroke-width="4"/>`);
A('trophy',320,380,`<defs>${LG('tro_g','#FFE9A3','#C28A0B')}</defs>
 <path d="M70 40 h180 v80 a90 90 0 0 1 -180 0z" fill="url(#tro_g)" stroke="#7A5A08" stroke-width="7"/><path d="M70 60 h-40 q0 80 60 90 M250 60 h40 q0 80 -60 90" fill="none" stroke="#7A5A08" stroke-width="12" stroke-linecap="round"/>
 <path d="M140 206 h40 v70 h-40z" fill="url(#tro_g)" stroke="#7A5A08" stroke-width="6"/><rect x="80" y="276" width="160" height="40" rx="6" fill="#5E3A1C" stroke="#3E2410" stroke-width="5"/><rect x="60" y="316" width="200" height="44" rx="6" fill="#7A4A24" stroke="#3E2410" stroke-width="5"/>
 <path d="M160 80 l12 26 h28 l-22 16 l8 28 l-26 -16 l-26 16 l8 -28 l-22 -16 h28z" fill="#FFF6C4"/>`);
stickX('man_king',`<circle cx="150" cy="112" r="50" fill="#FBF8F0"/><path d="M150 162 v104"/><path d="M150 266 l-38 96 M150 266 l40 94"/><path d="M150 194 q-46 10 -70 -20 M150 194 q46 20 56 60"/><path d="M128 104 h12 M160 104 h12" stroke-width="7"/><path d="M128 130 q22 10 44 0" stroke-width="7"/>`,`<path d="M106 168 h88 l30 200 h-148z" fill="#B0241A" stroke="#6E1C10" stroke-width="4"/>`,`<path d="M110 60 l4 -46 l22 22 l14 -30 l14 30 l22 -22 l4 46z" fill="#E7B531" stroke="#7A5A08" stroke-width="5" stroke-linejoin="round"/><path d="M80 174 l-14 -80" stroke="#7A5A08" stroke-width="7"/><circle cx="64" cy="86" r="12" fill="#E7B531" stroke="#7A5A08" stroke-width="4"/>`);
stickX('man_teacher',`<circle cx="130" cy="104" r="50" fill="#FBF8F0"/><path d="M130 154 v110"/><path d="M130 264 l-40 96 M130 264 l42 94"/><path d="M130 190 q-40 30 -50 70 M130 186 q60 -20 120 -96"/><path d="M110 96 h12 M140 96 h12" stroke-width="7"/><path d="M110 120 q20 14 40 0" stroke-width="7"/>`,'',`<path d="M108 86 h50" stroke="#161616" stroke-width="4"/><circle cx="116" cy="96" r="14" fill="none" stroke="#161616" stroke-width="4"/><circle cx="148" cy="96" r="14" fill="none" stroke="#161616" stroke-width="4"/>`);

/*@end ext_hist.js@*/
/*@ext_gen.js@*/
/* ---------- EVERYDAY / TECH ---------- */
A('coin1',120,120,`<defs>${RG('c1_g','#F4F6F8','#8E979F')}</defs><circle cx="60" cy="60" r="56" fill="url(#c1_g)" stroke="#4A525A" stroke-width="4"/><circle cx="60" cy="60" r="44" fill="none" stroke="#5E6A75" stroke-width="2"/><text x="60" y="78" text-anchor="middle" font-size="50" font-weight="800" fill="#3A4148">1</text><text x="60" y="36" text-anchor="middle" font-size="16" font-weight="800" fill="#3A4148">₹</text>`);
A('school',600,440,`<defs>${LG('sch_w','#FFE3B8','#D9A867')}</defs>
 <rect x="40" y="170" width="520" height="250" fill="url(#sch_w)" stroke="#6E4A1C" stroke-width="6"/><path d="M20 180 L300 40 L580 180z" fill="#C2361C" stroke="#6E1C10" stroke-width="6" stroke-linejoin="round"/>
 <circle cx="300" cy="120" r="34" fill="#FBF8F0" stroke="#6E1C10" stroke-width="5"/><path d="M300 98 v22 l14 10" stroke="#2B333B" stroke-width="5" fill="none" stroke-linecap="round"/>
 ${[0,1,2,3].map(i=>`<rect x="${80+i*120+(i>1?40:0)}" y="220" width="70" height="70" fill="#9FD3E8" stroke="#2B4A55" stroke-width="4"/>`).join('')}<rect x="255" y="300" width="90" height="120" fill="#5E3A1C" stroke="#3E2410" stroke-width="5"/>
 <path d="M300 40 v-30" stroke="#3E2410" stroke-width="5"/><path d="M300 10 l40 10 l-40 10z" fill="#2D6AA3"/>`);
A('bus',600,320,`<defs>${LG('bus_g','#FFC83D','#D88A0A',1)}</defs>
 <rect x="20" y="30" width="560" height="230" rx="30" fill="url(#bus_g)" stroke="#6E4A08" stroke-width="7"/>
 ${[0,1,2,3].map(i=>`<rect x="${50+i*110}" y="64" width="90" height="80" rx="8" fill="#9FD3E8" stroke="#2B4A55" stroke-width="4"/>`).join('')}<rect x="500" y="64" width="56" height="150" rx="8" fill="#9FD3E8" stroke="#2B4A55" stroke-width="4"/>
 <rect x="20" y="170" width="480" height="16" fill="#C2361C"/><circle cx="130" cy="262" r="44" fill="#2B2F36"/><circle cx="130" cy="262" r="18" fill="#9AA3AD"/><circle cx="460" cy="262" r="44" fill="#2B2F36"/><circle cx="460" cy="262" r="18" fill="#9AA3AD"/>`);
A('car',500,260,`<defs>${LG('car_g','#FF6B57','#B0241A',1)}</defs>
 <path d="M30 180 v-50 q0 -20 20 -24 l70 -10 l60 -60 q14 -12 34 -12 h130 q24 0 40 18 l50 54 l40 8 q20 6 20 26 v50z" fill="url(#car_g)" stroke="#6E1C10" stroke-width="7" stroke-linejoin="round"/>
 <path d="M150 100 l46 -46 h80 v46z M296 54 h50 l44 46 h-94z" fill="#9FD3E8" stroke="#2B4A55" stroke-width="4" stroke-linejoin="round"/>
 <circle cx="120" cy="190" r="42" fill="#2B2F36"/><circle cx="120" cy="190" r="17" fill="#9AA3AD"/><circle cx="380" cy="190" r="42" fill="#2B2F36"/><circle cx="380" cy="190" r="17" fill="#9AA3AD"/>`);
A('train',620,320,`<defs>${LG('trn_g','#5F8FC7','#1E3F70',1)}</defs>
 <path d="M20 60 h470 q90 0 110 110 v70 H20z" fill="url(#trn_g)" stroke="#11304F" stroke-width="7" stroke-linejoin="round"/>
 ${[0,1,2,3].map(i=>`<rect x="${50+i*105}" y="90" width="80" height="70" rx="8" fill="#FFF3C4" stroke="#11304F" stroke-width="4"/>`).join('')}<path d="M480 90 h40 q40 10 50 70 h-90z" fill="#9FD3E8" stroke="#11304F" stroke-width="4"/>
 <rect x="20" y="190" width="580" height="18" fill="#E7B531"/>${[90,220,400,530].map(x=>`<circle cx="${x}" cy="262" r="34" fill="#2B2F36"/><circle cx="${x}" cy="262" r="12" fill="#9AA3AD"/>`).join('')}<path d="M0 300 h620" stroke="#5E3A1C" stroke-width="10"/>`);
A('plane',560,300,`<defs>${LG('pln_g','#FFFFFF','#B5BEC6',1)}</defs>
 <path d="M240 140 l-110 -120 h50 l150 120z M240 170 l-110 120 h50 l150 -120z" fill="#5F8FC7" stroke="#1E3F70" stroke-width="5" stroke-linejoin="round"/>
 <path d="M40 130 q-30 -60 0 -80 l50 60 h380 q60 0 80 45 q-20 45 -80 45 H70 q-30 0 -30 -70z" fill="url(#pln_g)" stroke="#4A525A" stroke-width="6" stroke-linejoin="round"/>
 ${[0,1,2,3,4,5].map(i=>`<circle cx="${200+i*42}" cy="148" r="10" fill="#9FD3E8" stroke="#2B4A55" stroke-width="3"/>`).join('')}`);
A('factory',560,480,`<defs>${LG('fac_g','#C9CED3','#7E8790')}</defs><g transform="translate(0,60)">
 <path d="M20 400 V200 l120 -70 v70 l120 -70 v70 l120 -70 v70 h40 V40 h60 v360z" fill="url(#fac_g)" stroke="#3A4148" stroke-width="6" stroke-linejoin="round"/>
 <rect x="420" y="40" width="60" height="30" fill="#D8402B"/>${[0,1,2].map(i=>`<rect x="${50+i*120}" y="250" width="70" height="60" fill="#FFD98A" stroke="#3A4148" stroke-width="4"/>`).join('')}
 <path d="M450 30 q-30 -20 0 -40 q30 -20 70 -10" fill="none" stroke="#8E979F" stroke-width="16" stroke-linecap="round" opacity=".8"/></g>`);
A('tower',300,460,`<path d="M150 60 L60 440 M150 60 L240 440 M95 300 h110 M80 370 h140 M110 220 h80 M95 300 L205 370 M205 300 L95 370 M110 220 L190 300 M190 220 L110 300" stroke="#5E6A75" stroke-width="10" stroke-linecap="round" fill="none"/>
 <circle cx="150" cy="50" r="18" fill="#D8402B" stroke="#6E1C10" stroke-width="4"/><g fill="none" stroke="#2D8AC0" stroke-width="9" stroke-linecap="round"><path d="M100 30 q-24 20 0 40 M200 30 q24 20 0 40 M74 14 q-44 36 0 72 M226 14 q44 36 0 72"/></g>`);
A('robot',320,400,`<defs>${LG('rbt_g','#E9EDF0','#8E979F')}</defs>
 <path d="M160 20 v40" stroke="#4A525A" stroke-width="8"/><circle cx="160" cy="18" r="14" fill="#D8402B" stroke="#6E1C10" stroke-width="4"/>
 <rect x="60" y="60" width="200" height="150" rx="30" fill="url(#rbt_g)" stroke="#3A4148" stroke-width="7"/><rect x="88" y="94" width="144" height="70" rx="20" fill="#16222E"/><circle cx="125" cy="128" r="16" fill="#27D3C3"/><circle cx="195" cy="128" r="16" fill="#27D3C3"/>
 <rect x="80" y="220" width="160" height="150" rx="24" fill="url(#rbt_g)" stroke="#3A4148" stroke-width="7"/><rect x="120" y="250" width="80" height="50" rx="10" fill="#FFC83D" stroke="#7A5A08" stroke-width="4"/>
 <path d="M80 250 l-50 60 M240 250 l50 60" stroke="#3A4148" stroke-width="16" stroke-linecap="round"/>`);
A('chip',300,300,`<defs>${LG('chip_g','#3A4148','#16191C')}</defs><g stroke="#C28A0B" stroke-width="10" stroke-linecap="round">${[0,1,2,3,4].map(i=>`<path d="M${80+i*35} 20 v40 M${80+i*35} 240 v40 M20 ${80+i*35} h40 M240 ${80+i*35} h40"/>`).join('')}</g>
 <rect x="60" y="60" width="180" height="180" rx="20" fill="url(#chip_g)" stroke="#0A0C0E" stroke-width="6"/><rect x="100" y="100" width="100" height="100" rx="10" fill="none" stroke="#27D3C3" stroke-width="6"/><text x="150" y="166" text-anchor="middle" font-size="44" font-weight="800" fill="#27D3C3">AI</text>`);
A('lock',260,340,`<defs>${LG('lck_g','#FFE9A3','#C28A0B')}</defs><path d="M60 150 v-50 a70 70 0 0 1 140 0 v50" fill="none" stroke="#5E6A75" stroke-width="26"/>
 <rect x="20" y="140" width="220" height="180" rx="24" fill="url(#lck_g)" stroke="#7A5A08" stroke-width="7"/><circle cx="130" cy="215" r="22" fill="#3E2410"/><rect x="120" y="225" width="20" height="50" rx="6" fill="#3E2410"/>`);
A('key',360,180,`<defs>${LG('key_g','#FFE9A3','#C28A0B')}</defs><path d="M140 90 h200 v34 h-30 v-20 h-30 v30 h-30 v-30 h-110" fill="url(#key_g)" stroke="#7A5A08" stroke-width="6" stroke-linejoin="round"/>
 <circle cx="90" cy="90" r="70" fill="url(#key_g)" stroke="#7A5A08" stroke-width="7"/><circle cx="70" cy="90" r="22" fill="#FBF8F0" stroke="#7A5A08" stroke-width="5"/>`);
A('warning',380,340,`<defs>${LG('wrn_g','#FFE06A','#F2A80A',1)}</defs><path d="M190 20 L360 320 H20z" fill="url(#wrn_g)" stroke="#2B2F36" stroke-width="12" stroke-linejoin="round"/><rect x="176" y="110" width="28" height="120" rx="12" fill="#2B2F36"/><circle cx="190" cy="270" r="18" fill="#2B2F36"/>`);
A('stamp_ok',300,300,`<circle cx="150" cy="150" r="130" fill="none" stroke="#2A9A3E" stroke-width="16"/><circle cx="150" cy="150" r="104" fill="none" stroke="#2A9A3E" stroke-width="5"/><path d="M90 156 l40 42 l84 -92" fill="none" stroke="#2A9A3E" stroke-width="26" stroke-linecap="round" stroke-linejoin="round"/>`,{border:false});
A('stamp_no',300,300,`<circle cx="150" cy="150" r="130" fill="none" stroke="#C2361C" stroke-width="16"/><circle cx="150" cy="150" r="104" fill="none" stroke="#C2361C" stroke-width="5"/><path d="M100 100 l100 100 M200 100 l-100 100" fill="none" stroke="#C2361C" stroke-width="26" stroke-linecap="round"/>`,{border:false});
A('gift',320,340,`<defs>${LG('gft_g','#FF6B57','#B0241A')}</defs><rect x="30" y="140" width="260" height="180" rx="10" fill="url(#gft_g)" stroke="#6E1C10" stroke-width="6"/><rect x="16" y="100" width="288" height="56" rx="10" fill="url(#gft_g)" stroke="#6E1C10" stroke-width="6"/>
 <rect x="142" y="100" width="36" height="220" fill="#FFD21F" stroke="#8A6A00" stroke-width="4"/><path d="M160 100 q-90 -90 -90 -30 q0 30 90 30 q90 0 90 -30 q0 -60 -90 30z" fill="#FFD21F" stroke="#8A6A00" stroke-width="5"/>`);
A('apple',260,280,`<defs>${RG('apl_g','#FF8A74','#B0241A')}</defs><path d="M130 70 q-30 -20 -70 0 q-60 40 -30 140 q30 70 70 60 q20 -8 30 -8 q10 0 30 8 q40 10 70 -60 q30 -100 -30 -140 q-40 -20 -70 0z" fill="url(#apl_g)" stroke="#6E1C10" stroke-width="6"/>
 <path d="M130 70 q0 -40 20 -56" stroke="#5E3A1C" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M140 44 q40 -40 80 -10 q-40 30 -80 10z" fill="#4DA862" stroke="#1F5A28" stroke-width="4"/><path d="M70 110 q-14 30 0 60" stroke="#fff" stroke-width="10" fill="none" stroke-linecap="round" opacity=".5"/>`);
A('cow',460,340,`<defs>${LG('cow_g','#FFFFFF','#D6CFC0')}</defs>
 <rect x="80" y="100" width="270" height="140" rx="60" fill="url(#cow_g)" stroke="#4E4836" stroke-width="6"/><path d="M150 110 q30 30 0 70 q-40 -10 -40 -40z M260 150 q30 -10 40 30 q-20 30 -50 10z" fill="#3A3226"/>
 <path d="M110 230 v80 M150 236 v76 M290 236 v76 M330 230 v80" stroke="#4E4836" stroke-width="18" stroke-linecap="round"/>
 <path d="M350 120 q60 -30 90 20 q10 60 -40 70 q-50 0 -60 -40z" fill="url(#cow_g)" stroke="#4E4836" stroke-width="6"/><ellipse cx="420" cy="190" rx="26" ry="18" fill="#F2B8B0" stroke="#4E4836" stroke-width="4"/><circle cx="400" cy="144" r="7" fill="#161616"/>
 <path d="M370 110 l-10 -30 M420 104 l12 -28" stroke="#C99A55" stroke-width="10" stroke-linecap="round"/><path d="M80 140 q-40 20 -50 70" stroke="#4E4836" stroke-width="7" fill="none" stroke-linecap="round"/>`);
A('camera',340,260,`<defs>${LG('cam_g','#5E6A75','#1F262D')}</defs><rect x="20" y="60" width="300" height="180" rx="24" fill="url(#cam_g)" stroke="#11161B" stroke-width="6"/><rect x="110" y="30" width="110" height="40" rx="10" fill="#3A4148" stroke="#11161B" stroke-width="5"/>
 <circle cx="170" cy="150" r="66" fill="#16222E" stroke="#9AA3AD" stroke-width="10"/><circle cx="170" cy="150" r="34" fill="#2D6AA3"/><circle cx="154" cy="134" r="10" fill="#fff" opacity=".7"/><circle cx="276" cy="96" r="10" fill="#D8402B"/>`);
A('mic',220,400,`<defs>${LG('mic_g','#E9EDF0','#7E8790')}</defs><rect x="60" y="20" width="100" height="190" rx="50" fill="url(#mic_g)" stroke="#2B333B" stroke-width="7"/>
 <path d="M78 80 h64 M78 110 h64 M78 140 h64" stroke="#5E6A75" stroke-width="5"/><path d="M30 150 q0 110 80 110 q80 0 80 -110" fill="none" stroke="#2B333B" stroke-width="12" stroke-linecap="round"/><path d="M110 260 v90 M60 360 h100" stroke="#2B333B" stroke-width="14" stroke-linecap="round"/>`);
A('play',260,260,`<defs>${RG('ply_g','#FF8A74','#B0241A')}</defs><circle cx="130" cy="130" r="118" fill="url(#ply_g)" stroke="#6E1C10" stroke-width="7"/><path d="M100 76 L190 130 L100 184z" fill="#FFFFFF" stroke="#FFFFFF" stroke-width="8" stroke-linejoin="round"/>`);
A('target',320,320,`${[140,108,76,44].map((r,i)=>`<circle cx="160" cy="160" r="${r}" fill="${i%2?'#FBF8F0':'#D8402B'}" stroke="#6E1C10" stroke-width="5"/>`).join('')}<circle cx="160" cy="160" r="14" fill="#6E1C10"/><path d="M160 160 L290 30" stroke="#3E2410" stroke-width="9" stroke-linecap="round"/><path d="M290 30 l-6 34 l-28 -28z" fill="#3E2410"/>`);

/*@end ext_gen.js@*/
/*@ext_person.js@*/
/* ---------- PERSON builder: PERSON('name',{pose,face,hat,body,color,hold,shield,extra:[...],card}) ----------
   pose: stand cheer point think walk run hold raise shock sad give fight      face: smile happy sad angry shock think sick neutral sleep
   hat: crown helmet turban cap grad hardhat hair bun towel band            body: shirt robe coat armor dress apron (with color)
   hold (right hand): sword spear flag staff book phone bag torch money mic hammer plant tube        shield:true (left hand)
   extra: sweat q bang tear zzz heart            card:false = cut-out figure without the paper page */
const POSES={stand:{lh:[106,262],rh:[196,262],lf:[112,362],rf:[192,360]},cheer:{lh:[72,104],rh:[230,102]},point:{rh:[268,138],lh:[92,258]},
 think:{rh:[174,152],re:[222,216],lh:[104,252]},walk:{lf:[94,352],rf:[208,358],lh:[92,244],rh:[214,228]},run:{hx:164,hipx:140,lf:[66,332],rf:[216,350],lh:[84,214],rh:[230,196]},
 hold:{rh:[236,216],lh:[104,258]},raise:{rh:[234,114],lh:[100,256]},shock:{lh:[64,186],rh:[238,184]},sad:{hy:114,lh:[118,282],rh:[184,282]},
 give:{rh:[262,208],lh:[104,258]},fight:{rh:[238,122],lh:[74,204],lf:[94,356],rf:[214,356]}};
function PERSON(name,o){o=o||{};const p=Object.assign({hx:150,hy:104,hipx:150,hipy:264,lh:[106,262],rh:[196,262],lf:[112,362],rf:[192,360]},POSES[o.pose||'stand']||{});
 const hx=p.hx,hy=p.hy,sx=(hx*2+p.hipx)/3,sy=hy+86,K='#161616',col=o.color||'#2D6AA3',[rx,ry]=p.rh,[lx,ly]=p.lh;let under='',cloth='',over='',hat='',prop='',face='';
 const arm=(h,e)=>{const c=e||[(sx+h[0])/2+(h[1]<sy?0:(h[0]>sx?10:-10)),(sy+h[1])/2+(h[1]<sy?-6:18)];return `M${sx} ${sy} Q${c[0]} ${c[1]} ${h[0]} ${h[1]}`};
 const body=`<path d="M${hx} ${hy+50} Q${(hx+p.hipx)/2+4} ${(hy+50+p.hipy)/2} ${p.hipx} ${p.hipy}"/><path d="M${p.hipx} ${p.hipy} L${p.lf[0]} ${p.lf[1]} M${p.hipx} ${p.hipy} L${p.rf[0]} ${p.rf[1]}"/>`;
 const arms=`<path d="${arm(p.lh,p.le)}"/><path d="${arm(p.rh,p.re)}"/>`;
 const T=(w1,w2,y2,c,k)=>`<path d="M${sx-w1} ${sy-16} L${sx+w1} ${sy-16} L${p.hipx+w2} ${y2} L${p.hipx-w2} ${y2}Z" fill="${c}" stroke="${k}" stroke-width="5" stroke-linejoin="round"/>`;
 if(o.body==='shirt')cloth=T(30,28,p.hipy+4,col,'#1b2a3a');
 if(o.body==='robe')cloth=T(34,62,p.hipy+78,col,'#3a1410');
 if(o.body==='dress')cloth=T(28,58,p.hipy+66,col,'#3a1430')+`<path d="M${sx-26} ${sy-10} L${p.hipx+34} ${p.hipy+20}" stroke="#FFD21F" stroke-width="9" stroke-linecap="round"/>`;
 if(o.body==='coat')cloth=T(34,42,p.hipy+44,'#FFFFFF','#5E6A75')+`<path d="M${sx} ${sy-16} V${p.hipy+44} M${sx} ${sy-16} l-18 34 M${sx} ${sy-16} l18 34" stroke="#5E6A75" stroke-width="4" fill="none"/><rect x="${sx+10}" y="${sy+34}" width="24" height="24" rx="4" fill="#D8402B"/><path d="M${sx+22} ${sy+38} v16 M${sx+14} ${sy+46} h16" stroke="#fff" stroke-width="5"/>`;
 if(o.body==='armor')cloth=T(34,30,p.hipy+8,'#B5BEC6','#3A4148')+`<path d="M${sx-30} ${sy+16} h60 M${sx-30} ${sy+44} h60" stroke="#3A4148" stroke-width="4"/>`+T(34,30,sy+2,'#8E979F','#3A4148').replace(`${p.hipx+30} ${sy+2}`,`${sx+34} ${sy+2}`).replace(`${p.hipx-30} ${sy+2}`,`${sx-34} ${sy+2}`);
 if(o.body==='apron')cloth=T(24,30,p.hipy+40,'#FBF8F0','#8E979F');
 const F=o.face||'smile',ex=16,ey=hy-8,my=hy+20;
 const eye={smile:`<path d="M${hx-ex-7} ${ey} h14 M${hx+ex-7} ${ey} h14"/>`,happy:`<path d="M${hx-ex-8} ${ey+3} q8 -12 16 0 M${hx+ex-8} ${ey+3} q8 -12 16 0"/>`,sad:`<path d="M${hx-ex-7} ${ey} h14 M${hx+ex-7} ${ey} h14"/>`,
  angry:`<path d="M${hx-ex-9} ${ey-8} l18 8 M${hx+ex+9} ${ey-8} l-18 8"/><circle cx="${hx-ex}" cy="${ey+6}" r="4" fill="${K}"/><circle cx="${hx+ex}" cy="${ey+6}" r="4" fill="${K}"/>`,
  shock:`<circle cx="${hx-ex}" cy="${ey}" r="7" fill="${K}"/><circle cx="${hx+ex}" cy="${ey}" r="7" fill="${K}"/>`,think:`<path d="M${hx-ex-8} ${ey+2} h16 M${hx+ex-8} ${ey-3} h16"/>`,
  sick:`<path d="M${hx-ex-8} ${ey} q8 6 16 0 M${hx+ex-8} ${ey} q8 6 16 0"/>`,neutral:`<circle cx="${hx-ex}" cy="${ey}" r="5" fill="${K}"/><circle cx="${hx+ex}" cy="${ey}" r="5" fill="${K}"/>`,sleep:`<path d="M${hx-ex-8} ${ey} q8 8 16 0 M${hx+ex-8} ${ey} q8 8 16 0"/>`}[F]||'';
 const mouth={smile:`<path d="M${hx-20} ${my-4} q20 18 40 0"/>`,happy:`<path d="M${hx-24} ${my-6} q24 28 48 0"/>`,sad:`<path d="M${hx-20} ${my+8} q20 -18 40 0"/>`,angry:`<path d="M${hx-18} ${my+6} q18 -10 36 0"/>`,
  shock:`<ellipse cx="${hx}" cy="${my+4}" rx="10" ry="14"/>`,think:`<path d="M${hx-12} ${my+2} q14 7 26 -3"/>`,sick:`<path d="M${hx-18} ${my+8} q18 -12 36 0"/>`,neutral:`<path d="M${hx-14} ${my+2} h28"/>`,sleep:`<ellipse cx="${hx}" cy="${my+4}" rx="6" ry="8"/>`}[F]||'';
 face=`<g fill="none" stroke="${K}" stroke-width="7" stroke-linecap="round">${eye}${mouth}</g>`+(F==='sick'?`<ellipse cx="${hx-30}" cy="${hy+16}" rx="11" ry="7" fill="#E35E46" opacity=".5"/><ellipse cx="${hx+30}" cy="${hy+16}" rx="11" ry="7" fill="#E35E46" opacity=".5"/>`:'');
 const H=o.hat;
 if(H==='crown')hat=`<path d="M${hx-42} ${hy-38} l4 -50 l22 24 l16 -32 l16 32 l22 -24 l4 50z" fill="#E7B531" stroke="#7A5A08" stroke-width="5" stroke-linejoin="round"/><circle cx="${hx}" cy="${hy-52}" r="6" fill="#D8402B"/>`;
 if(H==='helmet')hat=`<path d="M${hx-56} ${hy-4} a56 58 0 0 1 112 0 l-14 0 l0 -14 h-84 l0 14z" fill="#9AA3AD" stroke="#3A4148" stroke-width="5" stroke-linejoin="round"/><path d="M${hx} ${hy-62} q24 -34 50 -14 q-30 -4 -50 14z" fill="#D8402B" stroke="#6E1C10" stroke-width="4"/>`;
 if(H==='turban')hat=`<path d="M${hx-54} ${hy-22} q4 -60 54 -62 q50 2 54 62 q-54 -26 -108 0z" fill="${o.hatColor||'#E35E46'}" stroke="#6E1C10" stroke-width="5" stroke-linejoin="round"/><path d="M${hx-44} ${hy-44} q44 -24 88 0 M${hx-28} ${hy-66} q28 -12 56 0" fill="none" stroke="#6E1C10" stroke-width="4"/>`;
 if(H==='cap')hat=`<path d="M${hx-50} ${hy-24} a50 46 0 0 1 100 0z" fill="${o.hatColor||'#2D6AA3'}" stroke="#11304F" stroke-width="5"/><path d="M${hx+40} ${hy-26} h46" stroke="#11304F" stroke-width="12" stroke-linecap="round"/>`;
 if(H==='grad')hat=`<path d="M${hx-70} ${hy-56} L${hx} ${hy-84} L${hx+70} ${hy-56} L${hx} ${hy-30}Z" fill="#2B2F36" stroke="#0A0C0E" stroke-width="4" stroke-linejoin="round"/><path d="M${hx+56} ${hy-52} v40" stroke="#E7B531" stroke-width="5"/><circle cx="${hx+56}" cy="${hy-8}" r="8" fill="#E7B531"/>`;
 if(H==='hardhat')hat=`<path d="M${hx-52} ${hy-26} a52 50 0 0 1 104 0z" fill="#FFC83D" stroke="#7A5A08" stroke-width="5"/><rect x="${hx-64}" y="${hy-30}" width="128" height="14" rx="7" fill="#FFC83D" stroke="#7A5A08" stroke-width="5"/>`;
 if(H==='hair')under+=`<path d="M${hx-58} ${hy+90} q-16 -150 58 -152 q74 2 58 152 q-20 -30 -24 -90 h-68 q-4 60 -24 90z" fill="#2B1B10" stroke="#161616" stroke-width="4" stroke-linejoin="round"/>`;
 if(H==='bun')hat=`<circle cx="${hx}" cy="${hy-64}" r="22" fill="#2B1B10" stroke="#161616" stroke-width="4"/><path d="M${hx-50} ${hy-18} a50 50 0 0 1 100 0 q-50 -30 -100 0z" fill="#2B1B10" stroke="#161616" stroke-width="4"/>`;
 if(H==='towel')hat=`<path d="M${hx-46} ${hy-46} q46 -22 92 0 l-6 30 q-40 -16 -80 0z" fill="#FFFFFF" stroke="#5E6A75" stroke-width="5" stroke-linejoin="round"/><path d="M${hx-32} ${hy-36} h64" stroke="#9FD3E8" stroke-width="4"/>`;
 if(H==='band')hat=`<path d="M${hx-49} ${hy-22} q49 -16 98 0" fill="none" stroke="${o.hatColor||'#D8402B'}" stroke-width="12"/>`;
 const G=o.hold;
 if(G==='sword')prop=`<g transform="rotate(${ry<160?18:60} ${rx} ${ry})"><path d="M${rx-8} ${ry-10} v-120 l8 -22 l8 22 v120z" fill="#E9EDF0" stroke="#4A525A" stroke-width="4" stroke-linejoin="round"/><rect x="${rx-22}" y="${ry-12}" width="44" height="10" rx="4" fill="#C28A0B" stroke="#6E4A08" stroke-width="3"/><rect x="${rx-5}" y="${ry-2}" width="10" height="24" fill="#5E3A1C"/></g>`;
 const st=Math.max(-2,ry-150);if(G==='spear')prop=`<path d="M${rx} ${Math.min(ry+130,396)} V${st}" stroke="#7A4A24" stroke-width="9" stroke-linecap="round"/><path d="M${rx-14} ${st+4} L${rx} ${st-46} L${rx+14} ${st+4}Z" fill="#C9CED3" stroke="#4A525A" stroke-width="4" stroke-linejoin="round"/>`;
 if(G==='flag')prop=`<path d="M${rx} ${ry+40} V${ry-150}" stroke="#5E3A1C" stroke-width="9" stroke-linecap="round"/><path d="M${rx+4} ${ry-146} q34 -14 62 4 v58 q-28 -18 -62 -4z" fill="${o.flagColor||'#D8402B'}" stroke="#6E1C10" stroke-width="4" stroke-linejoin="round"/>`;
 if(G==='staff')prop=`<path d="M${rx} ${ry+120} V${ry-110}" stroke="#7A5A08" stroke-width="8" stroke-linecap="round"/><circle cx="${rx}" cy="${ry-122}" r="14" fill="#E7B531" stroke="#7A5A08" stroke-width="4"/>`;
 if(G==='book')prop=`<rect x="${rx-6}" y="${ry-34}" width="56" height="68" rx="5" fill="#2F7D4F" stroke="#1F5A28" stroke-width="4" transform="rotate(-10 ${rx} ${ry})"/><path d="M${rx+6} ${ry-18} h30 M${rx+6} ${ry-4} h30" stroke="#FBF8F0" stroke-width="4" transform="rotate(-10 ${rx} ${ry})"/>`;
 if(G==='phone')prop=`<rect x="${rx-8}" y="${ry-44}" width="40" height="70" rx="8" fill="#2B2F36" stroke="#0A0C0E" stroke-width="3" transform="rotate(12 ${rx} ${ry})"/><rect x="${rx-3}" y="${ry-38}" width="30" height="54" rx="4" fill="#9FD3E8" transform="rotate(12 ${rx} ${ry})"/>`;
 if(G==='bag')prop=`<path d="M${rx-16} ${ry+6} q16 -26 32 0" fill="none" stroke="#5E3A1C" stroke-width="6"/><rect x="${rx-30}" y="${ry+4}" width="60" height="58" rx="8" fill="#C99A55" stroke="#5E3A1C" stroke-width="4"/>`;
 if(G==='torch')prop=`<path d="M${rx} ${ry+30} V${ry-40}" stroke="#7A4A24" stroke-width="10" stroke-linecap="round"/><path d="M${rx} ${ry-100} q26 30 14 54 q-14 16 -28 0 q-12 -24 14 -54z" fill="#FFB21F" stroke="#C2361C" stroke-width="4"/>`;
 if(G==='money')prop=`<g transform="rotate(-12 ${rx} ${ry})"><rect x="${rx-8}" y="${ry-26}" width="78" height="44" rx="4" fill="#9ED3A6" stroke="#1F5A28" stroke-width="4"/><circle cx="${rx+31}" cy="${ry-4}" r="12" fill="none" stroke="#1F5A28" stroke-width="3"/></g>`;
 if(G==='mic')prop=`<path d="M${rx} ${ry+26} V${ry-20}" stroke="#2B2F36" stroke-width="8" stroke-linecap="round"/><rect x="${rx-13}" y="${ry-62}" width="26" height="44" rx="13" fill="#8E979F" stroke="#2B2F36" stroke-width="4"/>`;
 if(G==='hammer')prop=`<g transform="rotate(20 ${rx} ${ry})"><path d="M${rx} ${ry+24} V${ry-70}" stroke="#7A4A24" stroke-width="9" stroke-linecap="round"/><rect x="${rx-30}" y="${ry-94}" width="60" height="28" rx="5" fill="#5E6A75" stroke="#2B333B" stroke-width="4"/></g>`;
 if(G==='plant')prop=`<path d="M${rx} ${ry+4} q-2 -30 0 -52" stroke="#2A7A3A" stroke-width="7" fill="none"/><path d="M${rx} ${ry-34} q-34 0 -42 -32 q34 -6 42 32z M${rx} ${ry-46} q30 -6 38 -36 q-36 0 -38 36z" fill="#4DA862" stroke="#1F5A28" stroke-width="4"/>`;
 if(G==='tube')prop=`<g transform="rotate(14 ${rx} ${ry})"><path d="M${rx-10} ${ry-70} h20 v80 a10 10 0 0 1 -20 0z" fill="#EAF6F8" stroke="#2B4A55" stroke-width="4"/><path d="M${rx-8} ${ry-26} h16 v36 a8 8 0 0 1 -16 0z" fill="#27D3C3"/></g>`;
 if(o.shield)over+=`<path d="M${lx} ${ly-52} l40 12 q0 60 -40 90 q-40 -30 -40 -90z" fill="#2D6AA3" stroke="#E7B531" stroke-width="7" stroke-linejoin="round"/>`;
 for(const e of o.extra||[]){
  if(e==='sweat')over+=`<path d="M${hx+62} ${hy-8} q8 14 0 22 q-8 -8 0 -22z M${hx-70} ${hy+6} q7 12 0 19 q-7 -7 0 -19z" fill="#2D8AC0"/>`;
  if(e==='q')over+=`<path d="M${hx+76} ${hy-34} q0 -24 22 -24 q22 0 22 20 q0 16 -20 24 v12 M${hx+100} ${hy+18} v2" stroke="#D8402B" stroke-width="8" fill="none" stroke-linecap="round"/>`;
  if(e==='bang')over+=`<path d="M${hx+64} ${hy-44} l14 -22 M${hx+78} ${hy-22} l24 -10 M${hx-66} ${hy-44} l-14 -22" stroke="${K}" stroke-width="6" stroke-linecap="round"/>`;
  if(e==='tear')over+=`<path d="M${hx+46} ${hy-8} q10 16 0 26" stroke="#2D6AA3" stroke-width="6" fill="none" stroke-linecap="round"/>`;
  if(e==='zzz')over+=`<path d="M${hx+60} ${hy-40} h22 l-22 26 h22 M${hx+92} ${hy-74} h16 l-16 18 h16" stroke="#2D6AA3" stroke-width="5" fill="none" stroke-linejoin="round" stroke-linecap="round"/>`;
  if(e==='heart')over+=`<path d="M${hx+84} ${hy-20} c-22 -16 -26 -24 -26 -32 a13 13 0 0 1 26 -5 a13 13 0 0 1 26 5 c0 8 -4 16 -26 32z" fill="#D8402B"/>`}
 const card=o.card!==false,headFill=F==='sick'?'#F7D6CC':'#FBF8F0';
 A(name,360,470,'<g transform="translate(30,60)">'+(card?`<path d="M8 14 L290 6 L296 392 L12 396 Z" fill="#FBF8F0" stroke="#CFC8B6" stroke-width="2"/>`:'')+under+`<g fill="none" stroke="${K}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round">${body}</g>${cloth}<g fill="none" stroke="${K}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round">${arms}<circle cx="${hx}" cy="${hy}" r="50" fill="${headFill}"/></g>${face}${hat}${prop}${over}</g>`,card?{border:false}:undefined)}
window.PERSON=PERSON;
PERSON('man_soldier',{pose:'hold',hat:'helmet',body:'armor',hold:'spear',shield:true,face:'angry'});
PERSON('man_fight',{pose:'fight',hat:'helmet',body:'armor',hold:'sword',face:'angry'});
PERSON('man_farmer',{pose:'hold',hat:'turban',body:'shirt',color:'#9A6A3E',hold:'plant',face:'happy'});
PERSON('man_student',{pose:'hold',hat:'grad',body:'shirt',color:'#2D6AA3',hold:'book',face:'smile'});
PERSON('man_scientist',{pose:'raise',body:'coat',hold:'tube',face:'happy'});
PERSON('man_worker',{pose:'raise',hat:'hardhat',body:'shirt',color:'#E7B531',hold:'hammer'});
PERSON('man_merchant',{pose:'give',hat:'turban',hatColor:'#E7B531',body:'shirt',color:'#2F7D4F',hold:'money',face:'happy'});
PERSON('man_reporter',{pose:'hold',body:'shirt',color:'#5E6A75',hold:'mic'});
PERSON('man_phone',{pose:'hold',body:'shirt',color:'#2D6AA3',hold:'phone'});
PERSON('man_angry',{pose:'shock',face:'angry',extra:['bang']});
PERSON('man_run',{pose:'run',face:'shock',extra:['sweat']});
PERSON('man_cheer',{pose:'cheer',face:'happy'});
PERSON('man_sleep',{pose:'sad',face:'sleep',extra:['zzz']});
PERSON('man_torch',{pose:'raise',hold:'torch',face:'smile'});
PERSON('man_flag',{pose:'raise',hold:'flag',face:'happy'});
PERSON('woman',{pose:'stand',hat:'hair',body:'dress',color:'#B0407A'});
PERSON('woman_happy',{pose:'cheer',hat:'hair',body:'dress',color:'#B0407A',face:'happy'});
PERSON('woman_think',{pose:'think',hat:'hair',body:'dress',color:'#2F7D4F',face:'think',extra:['q']});
PERSON('woman_sad',{pose:'sad',hat:'hair',body:'dress',color:'#5E6A75',face:'sad',extra:['tear']});
PERSON('woman_doctor',{pose:'point',hat:'bun',body:'coat',face:'smile'});
PERSON('woman_teacher',{pose:'point',hat:'bun',body:'dress',color:'#2D6AA3',hold:'book'});

/*@end ext_person.js@*/
/*@EXT@*/
window.ASSETS=OUT;
