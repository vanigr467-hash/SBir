/* Injected ONCE into the main Streamlit page. Gives every section:
   full-screen confetti / fireworks / hearts, music player, floating "I love you" button,
   a "surprises found" counter and the hidden final message. */
window.__sirBoot = function(cfg){
  var D=document, W=window, M=D.querySelector('[data-testid="stMain"]');
  if(W.__sir){ W.__sir.configure(cfg); return; }

  var css=D.createElement('style');
  css.textContent=
  '#sir-bg{position:fixed;inset:0;pointer-events:none;z-index:1;overflow:hidden}'+
  '#sir-bg span{position:absolute;bottom:-40px;opacity:0;animation:sirUp linear infinite;filter:drop-shadow(0 0 6px rgba(255,150,190,.6))}'+
  '@keyframes sirUp{0%{transform:translateY(0) rotate(0);opacity:0}10%{opacity:.7}90%{opacity:.5}100%{transform:translateY(-115vh) rotate(40deg);opacity:0}}'+
  '#sir-fx{position:fixed;inset:0;width:100%;height:100%;pointer-events:none;z-index:99998}'+
  '#sir-bar{position:fixed;left:12px;bottom:12px;z-index:99999;display:flex;gap:8px;align-items:center;padding:7px 10px;border-radius:999px;'+
  'background:rgba(255,255,255,.82);backdrop-filter:blur(10px);box-shadow:0 6px 22px rgba(160,110,180,.3);font:600 13px Georgia,serif;color:#6a3b5a}'+
  '#sir-bar button{border:0;cursor:pointer;width:34px;height:34px;border-radius:50%;font-size:16px;background:linear-gradient(135deg,#f08fb0,#b79cf0);color:#fff}'+
  '#sir-bar button:hover{transform:scale(1.1)}#sir-prog{padding:0 6px 0 2px;white-space:nowrap}'+
  '#sir-ily{position:fixed;right:14px;bottom:14px;z-index:99999;border:0;cursor:pointer;padding:12px 20px;border-radius:999px;color:#fff;font:700 16px Georgia,serif;'+
  'background:linear-gradient(135deg,#f06a9a,#b57cf0);box-shadow:0 8px 26px rgba(230,90,150,.55);animation:sirBeat 1.6s infinite}'+
  '@keyframes sirBeat{0%,100%{transform:scale(1)}15%{transform:scale(1.1)}30%{transform:scale(1)}45%{transform:scale(1.07)}}'+
  '#sir-toast{position:fixed;left:50%;bottom:78px;transform:translate(-50%,20px);opacity:0;z-index:99999;padding:12px 22px;border-radius:999px;background:#fff;color:#6a3b5a;'+
  'font:600 17px Georgia,serif;box-shadow:0 10px 30px rgba(160,110,180,.35);transition:.4s;pointer-events:none;max-width:90vw;text-align:center}'+
  '#sir-toast.on{opacity:1;transform:translate(-50%,0)}'+
  '#sir-modal{position:fixed;inset:0;z-index:100000;display:none;align-items:center;justify-content:center;background:rgba(80,30,70,.45);backdrop-filter:blur(6px);padding:18px}'+
  '#sir-modal.on{display:flex;animation:sirFade .6s}'+
  '@keyframes sirFade{from{opacity:0}to{opacity:1}}'+
  '#sir-card{max-width:520px;text-align:center;padding:34px 28px;border-radius:30px;background:linear-gradient(160deg,#fff,#ffe9f1 60%,#efe5ff);box-shadow:0 0 70px rgba(255,140,190,.8);color:#6a3b5a}'+
  '#sir-card h2{font:600 clamp(1.5rem,5vw,2.1rem) "Segoe Script","Bradley Hand","Brush Script MT",cursive;margin:0 0 12px}'+
  '#sir-card p{font:1.15rem/1.7 Georgia,serif;margin:0 0 18px}'+
  '#sir-card button{border:0;cursor:pointer;padding:11px 26px;border-radius:999px;color:#fff;font:600 16px Georgia,serif;background:linear-gradient(135deg,#f08fb0,#b79cf0)}'+
  '@media (max-width:520px){#sir-ily{padding:10px 14px;font-size:14px}#sir-prog{display:none}}'+
  '@media (prefers-reduced-motion:reduce){#sir-bg span{animation:none;opacity:.35;bottom:auto}}';
  D.head.appendChild(css);

  function el(tag,id,html){var e=D.createElement(tag);if(id)e.id=id;if(html)e.innerHTML=html;D.body.appendChild(e);return e;}

  /* ---------- floating hearts / stars background ---------- */
  var bg=el('div','sir-bg'), em=['💖','✨','🌸','⭐','💗','🌷','💫','🤍'];
  for(var i=0;i<22;i++){var s=D.createElement('span');s.textContent=em[i%em.length];
    s.style.left=(Math.random()*100)+'%';s.style.fontSize=(12+Math.random()*20)+'px';
    s.style.animationDuration=(14+Math.random()*16)+'s';s.style.animationDelay=(-Math.random()*26)+'s';bg.appendChild(s);}

  /* ---------- fx canvas ---------- */
  var cv=el('canvas','sir-fx'), cx=cv.getContext('2d'), P=[], run=false, last=0;
  function size(){cv.width=W.innerWidth;cv.height=W.innerHeight;} size(); W.addEventListener('resize',size);
  var COL=['#f08fb0','#cdb4f6','#ffd8be','#ffffff','#e8b4a0','#ffd1dc','#ffe08a','#b79cf0'];
  function rc(){return COL[Math.floor(Math.random()*COL.length)];}
  function heart(x,y,s){cx.beginPath();cx.moveTo(x,y+s*.3);cx.bezierCurveTo(x,y-s*.2,x-s,y-s*.2,x-s,y+s*.35);cx.bezierCurveTo(x-s,y+s*.8,x,y+s*1.05,x,y+s*1.3);
    cx.bezierCurveTo(x,y+s*1.05,x+s,y+s*.8,x+s,y+s*.35);cx.bezierCurveTo(x+s,y-s*.2,x,y-s*.2,x,y+s*.3);cx.fill();}
  function loop(t){
    var dt=Math.min(32,t-last)/16.7; last=t; cx.clearRect(0,0,cv.width,cv.height);
    P=P.filter(function(p){
      p.life-=dt; if(p.life<=0) return false;
      if(p.d) { p.d-=dt; if(p.d>0) return true; }
      p.x+=p.vx*dt; p.y+=p.vy*dt; p.vy+=(p.g||0)*dt; p.vx*=(p.drag||1); p.r+=(p.vr||0)*dt;
      var a=Math.min(1,p.life/(p.fade||30)); cx.globalAlpha=Math.max(0,a); cx.fillStyle=p.c;
      if(p.k==='c'){cx.save();cx.translate(p.x,p.y);cx.rotate(p.r);cx.fillRect(-p.s/2,-p.s/3,p.s,p.s*.6);cx.restore();}
      else if(p.k==='s'){cx.beginPath();cx.arc(p.x,p.y,p.s,0,6.3);cx.fill();}
      else if(p.k==='h'){cx.save();cx.translate(p.x+Math.sin(p.r)*14,p.y);heart(0,0,p.s);cx.restore();}
      else if(p.k==='p'){cx.save();cx.translate(p.x,p.y);cx.rotate(p.r);cx.beginPath();cx.ellipse(0,0,p.s,p.s*.55,0,0,6.3);cx.fill();cx.restore();}
      return p.y<cv.height+80 && p.y>-300;
    });
    cx.globalAlpha=1;
    if(P.length) requestAnimationFrame(loop); else run=false;
  }
  function go(){ if(!run){run=true;last=performance.now();requestAnimationFrame(loop);} }
  function confetti(n){ n=n||200; var w=cv.width;
    for(var i=0;i<n;i++){ var cannon=i%3; var x=cannon===0?Math.random()*w:(cannon===1?0:w);
      var y=cannon===0?-20-Math.random()*200:cv.height+10;
      P.push({k:'c',x:x,y:y,vx:cannon===0?(Math.random()-.5)*4:(cannon===1?4+Math.random()*9:-4-Math.random()*9),
        vy:cannon===0?2+Math.random()*4:-(10+Math.random()*13),g:.28,drag:.992,s:6+Math.random()*8,r:Math.random()*6,vr:(Math.random()-.5)*.35,
        c:rc(),life:220+Math.random()*120,fade:40});}
    go(); }
  function burst(x,y){ var c1=rc(),c2=rc(),n=70; for(var i=0;i<n;i++){var a=Math.PI*2*i/n,v=2+Math.random()*5.5;
      P.push({k:'s',x:x,y:y,vx:Math.cos(a)*v,vy:Math.sin(a)*v,g:.07,drag:.985,s:2+Math.random()*2,c:i%2?c1:c2,life:70+Math.random()*30,fade:40});} go(); }
  function fireworks(n){ n=n||6; for(var i=0;i<n;i++)(function(i){setTimeout(function(){burst(cv.width*(.15+Math.random()*.7),cv.height*(.15+Math.random()*.4));},i*520);})(i); }
  function hearts(n){ n=n||80; for(var i=0;i<n;i++){ P.push({k:'h',x:Math.random()*cv.width,y:cv.height+20+Math.random()*120,vx:0,vy:-(2+Math.random()*4),
      s:8+Math.random()*16,c:['#f06a9a','#ff8fb8','#ffb3cf','#c9a2f5','#ff5f8f'][i%5],r:Math.random()*6,vr:.05,life:260+Math.random()*100,fade:60,d:Math.random()*40}); } go(); }
  function petals(n){ n=n||60; for(var i=0;i<n;i++){ P.push({k:'p',x:Math.random()*cv.width,y:-20-Math.random()*300,vx:(Math.random()-.3)*1.5,vy:1+Math.random()*2,
      g:0,s:6+Math.random()*7,c:['#ffc0d3','#ffadc8','#ffd9e4','#f6a0bd'][i%4],r:Math.random()*6,vr:(Math.random()-.5)*.1,life:420,fade:60}); } go(); }

  /* ---------- toast ---------- */
  var toast=el('div','sir-toast'), tt;
  function say(t){toast.textContent=t;toast.classList.add('on');clearTimeout(tt);tt=setTimeout(function(){toast.classList.remove('on')},2800);}

  /* ---------- music (your file, or a soft built-in lullaby) ---------- */
  var audio=null, actx=null, master=null, synthTimer=null, playing=false, muted=false, bar=0;
  var CH=[[261.6,329.6,392],[220,261.6,329.6],[174.6,220,261.6],[196,246.9,293.7]];
  function note(f,t,d,v,type){var o=actx.createOscillator(),g=actx.createGain();o.type=type||'triangle';o.frequency.value=f;
    g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v,t+.04);g.gain.exponentialRampToValueAtTime(.0008,t+d);
    o.connect(g);g.connect(master);o.start(t);o.stop(t+d+.05);}
  function synthBar(){ var c=CH[bar%4],t=actx.currentTime+.05;
    for(var i=0;i<8;i++){ note(c[i%3]*(i>=6?2:1)*2,t+i*.4,1.3,.09); }
    c.forEach(function(f){note(f,t,3.1,.045,'sine');}); bar++; }
  function startSynth(){ if(!actx){var AC=W.AudioContext||W.webkitAudioContext;if(!AC)return;actx=new AC();master=actx.createGain();master.gain.value=muted?0:.8;master.connect(actx.destination);}
    if(actx.state==='suspended')actx.resume(); if(!synthTimer){synthBar();synthTimer=setInterval(synthBar,3200);} }
  function stopSynth(){ if(actx)actx.suspend(); clearInterval(synthTimer);synthTimer=null; }
  var S={cfg:cfg,done:{},goals:cfg.goals||[],shown:false};
  function ui(){ pb.textContent=playing?'⏸':'▶'; mb.textContent=muted?'🔇':'🔊'; }
  function play(){ if(playing)return; playing=true;
    if(S.cfg.audio){ if(!audio){audio=new Audio(S.cfg.audio);audio.loop=true;audio.volume=.55;} audio.muted=muted; audio.play().catch(function(){playing=false;ui();}); }
    else startSynth(); ui(); }
  function pause(){ playing=false; if(audio)audio.pause(); else stopSynth(); ui(); }
  function mute(){ muted=!muted; if(audio)audio.muted=muted; if(master)master.gain.value=muted?0:.8; ui(); }

  var bar_=el('div','sir-bar','<button id="sir-pb" title="Play / pause music" aria-label="Play or pause music">▶</button><button id="sir-mb" title="Mute / unmute" aria-label="Mute or unmute">🔊</button><span id="sir-prog"></span>');
  var pb=D.getElementById('sir-pb'), mb=D.getElementById('sir-mb'), prog=D.getElementById('sir-prog');
  pb.onclick=function(){playing?pause():play();}; mb.onclick=mute;

  /* ---------- I love you button ---------- */
  var ily=el('button','sir-ily'); ily.textContent=cfg.ily||'I ❤ You'; ily.setAttribute('aria-label','I love you');
  ily.onclick=function(){ var m=S.cfg.ilyMsgs||['I love you ❤️']; say(m[Math.floor(Math.random()*m.length)]); hearts(32); };

  /* ---------- hidden message ---------- */
  var modal=el('div','sir-modal','<div id="sir-card"><h2></h2><p></p><button>Close with a hug 🤗</button></div>');
  modal.querySelector('button').onclick=function(){modal.classList.remove('on');};
  function showHidden(){ modal.querySelector('h2').textContent=S.cfg.hiddenTitle||''; modal.querySelector('p').textContent=S.cfg.hiddenMsg||'';
    modal.classList.add('on'); confetti(260); fireworks(5); hearts(60); }
  function count(){ var n=0; S.goals.forEach(function(g){if(S.done[g])n++;}); return n; }
  function refresh(){ prog.textContent='✨ '+count()+'/'+S.goals.length+' surprises'; }
  S.mark=function(n){ if(S.goals.indexOf(n)<0||S.done[n])return; S.done[n]=true; refresh();
    if(!S.shown && count()===S.goals.length){ S.shown=true; setTimeout(showHidden,1600); } };
  S.reset=function(){ S.done={}; S.shown=false; modal.classList.remove('on'); refresh(); };

  S.confetti=confetti; S.fireworks=fireworks; S.hearts=hearts; S.petals=petals; S.say=say;
  S.music={play:play,pause:pause,mute:mute};
  S.configure=function(c){ var prev=S.cfg; S.cfg=c; S.goals=c.goals||S.goals; ily.textContent=c.ily||ily.textContent;
    if(prev.run!==c.run) S.reset(); refresh(); if(M) M.scrollTo({top:0}); };
  W.__sir=S; refresh(); ui();
};
