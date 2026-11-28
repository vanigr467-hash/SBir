"""Birthday cake with glowing candles. Blow into the mic (Web Audio) or tap the manual button."""
import random

import content as C
from utils import cake_image, js
from .base import render

CSS = """
.cakebox{max-width:380px;margin:6px auto 0;position:relative}
.cakebox svg{width:100%;height:auto;display:block;overflow:visible}
.fk{transform-box:fill-box;transform-origin:50% 100%;animation:flick .22s infinite alternate ease-in-out;transition:opacity .5s,transform .5s}
.gl{animation:glowp 1.4s infinite alternate}
.lean .fk{transform:skewX(-18deg) scaleY(.8)}
.out .fk,.out .gl{opacity:0;transform:scale(.2);animation:none}
.smk{opacity:0;stroke:#b9a9b7;stroke-width:3;fill:none;stroke-linecap:round}
.out .smk{animation:smoke 2.4s ease-out}
.plate{filter:drop-shadow(0 12px 14px rgba(150,90,130,.28))}
@keyframes flick{from{transform:scale(1,1) rotate(-3deg)}to{transform:scale(.92,1.1) rotate(3deg)}}
@keyframes glowp{from{opacity:.45}to{opacity:.9}}
@keyframes smoke{0%{opacity:.9;transform:translateY(0)}100%{opacity:0;transform:translateY(-40px)}}
.dim #sky{opacity:1}
#sky{position:absolute;inset:-30px -10px;border-radius:40px;background:radial-gradient(circle,rgba(255,225,150,.0),rgba(255,225,150,0));pointer-events:none;transition:opacity 1s}
.status{min-height:1.6em;color:var(--ink2);margin:.7rem auto;max-width:520px;font-size:1.02rem}
.privacy{font-size:.85rem;color:var(--ink2);opacity:.8;max-width:480px;margin:.2rem auto}
.msgbox{margin:18px auto 0;max-width:660px;padding:22px 20px;border-radius:26px;
  background:linear-gradient(135deg,rgba(240,143,176,.92),rgba(155,127,224,.92));box-shadow:0 0 50px rgba(240,143,176,.7)}
.msgbox p{margin:0}.m1{font-size:clamp(1.15rem,3.3vw,1.5rem);line-height:1.6;font-family:var(--hand)}
.m2{font-size:clamp(1.5rem,5vw,2.4rem);margin-top:.7rem!important;animation:beat 2s infinite}
.meter{height:6px;width:min(300px,70%);margin:6px auto 0;border-radius:6px;background:rgba(155,127,224,.2);overflow:hidden}
.meter i{display:block;height:100%;width:0;background:linear-gradient(90deg,#f08fb0,#9b7fe0);transition:width .08s}
"""


def _cake_svg(n: int) -> str:
    img = cake_image()
    random.seed(7)
    xs = [105 + (i + 1) * 150 / (n + 1) for i in range(n)]
    candles = ""
    for i, x in enumerate(xs):
        col = ["#ffc2d6", "#cdb4f6", "#ffe0a8"][i % 3]
        candles += f"""
<g class="cd" id="c{i}" transform="translate({x:.1f},0)">
  <rect x="-5" y="80" width="10" height="36" rx="3" fill="{col}"/>
  <path d="M-5,92 l10,-5 M-5,102 l10,-5 M-5,112 l10,-5" stroke="#fff" stroke-width="2.4" opacity=".8"/>
  <line x1="0" y1="80" x2="0" y2="73" stroke="#6b4a3a" stroke-width="2"/>
  <path class="smk" d="M0,70 c-5,-9 5,-15 0,-26"/>
  <g transform="translate(0,72)"><circle class="gl" cy="-12" r="18" fill="url(#fg)"/>
   <g class="fk" style="animation-delay:-{random.random():.2f}s"><path d="M0,0 C-8,-7 -8,-17 0,-29 C8,-17 8,-7 0,0Z" fill="url(#ff)"/>
   <path d="M0,-1 C-3.5,-5 -3.5,-10 0,-15 C3.5,-10 3.5,-5 0,-1Z" fill="#fff6c9"/></g></g>
</g>"""
    if img:
        body = f'<image href="{img}" x="30" y="108" width="300" height="190" preserveAspectRatio="xMidYMid meet"/>'
    else:
        drips = lambda x, w, y: "".join(f'<circle cx="{x + 10 + k * 20}" cy="{y + 16}" r="8" fill="#fff8f4"/>' for k in range(int(w // 20)))
        sprinkles = "".join(
            f'<rect x="{random.randint(95, 265)}" y="{random.randint(172, 210)}" width="7" height="2.8" rx="1.4" '
            f'fill="{random.choice(["#f08fb0", "#9b7fe0", "#ffb86b", "#7fd1c0"])}" transform="rotate({random.randint(0, 170)} 150 190)"/>'
            for _ in range(22))
        hearts = "".join(f'<path d="M0 3 C-5 -4 -12 3 0 12 C12 3 5 -4 0 3Z" fill="#f08fb0" transform="translate({x},258)"/>'
                         for x in range(80, 290, 34))
        body = f"""
<ellipse cx="180" cy="298" rx="160" ry="16" fill="#fff" stroke="#f1d6e4"/>
<rect x="50" y="216" width="260" height="76" rx="16" fill="url(#t3)"/>
<rect x="50" y="216" width="260" height="17" rx="8" fill="#fff8f4"/>{drips(50, 260, 216)}{hearts}
<rect x="80" y="160" width="200" height="62" rx="14" fill="url(#t2)"/>
<rect x="80" y="160" width="200" height="16" rx="8" fill="#fff8f4"/>{drips(80, 200, 160)}{sprinkles}
<rect x="106" y="108" width="148" height="56" rx="13" fill="url(#t1)"/>
<rect x="106" y="108" width="148" height="15" rx="7" fill="#fff8f4"/>{drips(106, 148, 108)}
<circle cx="132" cy="106" r="7" fill="#e0405f"/><circle cx="228" cy="106" r="7" fill="#e0405f"/>"""
    return f"""
<svg viewBox="0 0 360 320" xmlns="http://www.w3.org/2000/svg" id="cake" role="img" aria-label="Birthday cake with candles">
<defs>
 <radialGradient id="fg"><stop offset="0" stop-color="#ffe9a0"/><stop offset="1" stop-color="#ffe9a0" stop-opacity="0"/></radialGradient>
 <linearGradient id="ff" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#ff9b3d"/><stop offset=".6" stop-color="#ffd24d"/><stop offset="1" stop-color="#fff2a8"/></linearGradient>
 <linearGradient id="t1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd1e1"/><stop offset="1" stop-color="#f7a9c6"/></linearGradient>
 <linearGradient id="t2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e3d3ff"/><stop offset="1" stop-color="#c3a8f2"/></linearGradient>
 <linearGradient id="t3" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffdcc8"/><stop offset="1" stop-color="#f6b7a0"/></linearGradient>
</defs>
<g class="plate">{body}</g>{candles}
</svg>"""


def render_cake():
    n = C.CANDLE_COUNT
    body = f"""
<h2 class="title">{C.CAKE_TITLE}</h2>
<div class="cakebox" id="box">{_cake_svg(n)}</div>
<div class="meter hidden" id="meter"><i id="lvl"></i></div>
<div class="status" id="st">Tap the microphone and blow gently - or use the Blow button 💨</div>
<div>
  <button class="btn" id="mic">🎤 Blow with your voice</button>
  <button class="btn soft" id="manual">Blow the Candles 💨</button>
  <button class="btn soft hidden" id="relight">Light them again 🔥</button>
</div>
<div class="privacy" id="priv">Your browser asks for the microphone only after you tap the mic button. Nothing is recorded or sent anywhere.</div>
<div class="msgbox glow hidden" id="msg"><p class="m1">{C.CAKE_WISH_MESSAGE}</p><p class="m2">{C.CAKE_HAPPY_BIRTHDAY}</p></div>"""
    script = """
var N=__N__, cs=$$('.cd'), out=0, mic=null, ending=false, st=$('#st'), svg=$('#cake');
function setSt(t){st.textContent=t;}
function snuff(i){ var c=cs[i]; if(c && !c.classList.contains('out')){ c.classList.add('out'); out++; } }
function snuffUpTo(k){ for(var i=0;i<Math.min(k,N);i++) snuff(i); if(out>=N) finish(); }
async function finish(){
  if(ending)return; ending=true; stopMic(); svg.classList.remove('lean');
  setSt('✨ Make your wish... ✨'); await sleep(900);
  confetti(380); fireworks(4); bigHearts(40);
  var m=$('#msg'); m.classList.remove('hidden'); m.classList.add('pop'); fitFrame();
  $('#relight').classList.remove('hidden'); $('#mic').classList.add('hidden'); $('#manual').classList.add('hidden'); $('#priv').classList.add('hidden');
  setSt(''); mark('cake');
}
$('#manual').onclick=async function(){
  if(ending)return; stopMic(); svg.classList.add('lean'); setSt('Whooooosh... 💨');
  for(var i=0;i<N;i++){ await sleep(240); snuff(i); }
  await sleep(300); finish();
};
$('#relight').onclick=function(){
  cs.forEach(function(c){c.classList.remove('out')}); out=0; ending=false; svg.classList.remove('lean');
  $('#msg').classList.add('hidden'); $('#relight').classList.add('hidden'); $('#mic').classList.remove('hidden');
  $('#manual').classList.remove('hidden'); $('#priv').classList.remove('hidden'); setSt('Make another wish... 💫');
};
/* ---------- microphone: blow detection ---------- */
function stopMic(){
  if(!mic)return; mic.stop=true;
  try{mic.stream.getTracks().forEach(function(t){t.stop()});}catch(e){}
  try{mic.ctx.close();}catch(e){} mic=null; $('#meter').classList.add('hidden'); $('#mic').textContent='🎤 Blow with your voice';
}
$('#mic').onclick=async function(){
  if(ending)return; if(mic){stopMic();setSt('Microphone off.');return;}
  if(!navigator.mediaDevices||!navigator.mediaDevices.getUserMedia){ setSt('Microphone is not available here - please tap "Blow the Candles" 💨'); return; }
  setSt('Asking for the microphone... please tap Allow 🎤');
  var stream;
  try{ stream=await navigator.mediaDevices.getUserMedia({audio:{echoCancellation:false,noiseSuppression:false,autoGainControl:false}}); }
  catch(e){ setSt('No microphone access - no worries! Tap "Blow the Candles" 💨'); return; }
  var AC=window.AudioContext||window.webkitAudioContext, ctx=new AC(), src=ctx.createMediaStreamSource(stream), an=ctx.createAnalyser();
  an.fftSize=1024; an.smoothingTimeConstant=.3; src.connect(an);
  mic={stream:stream,ctx:ctx,stop:false}; $('#mic').textContent='🎤 Listening... (tap to stop)'; $('#meter').classList.remove('hidden');
  var td=new Uint8Array(an.fftSize), fd=new Uint8Array(an.frequencyBinCount), base=0, nb=0, t0=performance.now(), power=0, last=t0, quiet=0;
  setSt('Take a deep breath... and blow towards your device 💨');
  var m=mic;
  (function tick(){
    if(m.stop)return; var now=performance.now(), dt=(now-last)/1000; last=now;
    an.getByteTimeDomainData(td); var s=0; for(var i=0;i<td.length;i++){var v=(td[i]-128)/128; s+=v*v;} var rms=Math.sqrt(s/td.length);
    an.getByteFrequencyData(fd); var lo=0,all=1,lim=Math.floor(fd.length*0.08); for(var j=0;j<fd.length;j++){ all+=fd[j]; if(j<lim) lo+=fd[j]; }
    var lowRatio=lo/all;
    if(now-t0<700){ base=(base*nb+rms)/(nb+1); nb++; }
    else{
      var thr=Math.max(.07, base*2.6+.03);
      $('#lvl').style.width=Math.min(100,rms/(thr*1.6)*100)+'%';
      var blowing = rms>thr && lowRatio>.28;
      if(blowing){ power+=dt; svg.classList.add('lean'); snuffUpTo(Math.floor(power/.14)); }
      else { quiet+=dt; svg.classList.remove('lean'); power=Math.max(0,power-dt*.6); }
    }
    requestAnimationFrame(tick);
  })();
};
""".replace("__N__", str(n))
    render(body, script, CSS, height=860)
